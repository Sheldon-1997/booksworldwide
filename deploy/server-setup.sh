#!/usr/bin/env bash
# Puts booksworldwide.net on the owner's Linux server.
#
#   sudo bash server-setup.sh inspect    Read-only report about the server. Changes nothing.
#   sudo bash server-setup.sh site       Site folder, self-updater and nginx site (plain http for now).
#   sudo bash server-setup.sh forms      Forms service. Until the password is typed, submissions are saved and their emails wait.
#   sudo bash server-setup.sh password   Asks for the mailbox password (hidden) and checks the sign-in.
#   sudo bash server-setup.sh ssl        Certificate and https. Run after the domain points at this server.
#   sudo bash server-setup.sh check      Asks this server for the main pages and files and prints each answer.
#   sudo bash server-setup.sh status     Shows what is running, the live version and mail waiting to be sent.
#   sudo bash server-setup.sh test-mail  Sends one test email to the business inbox.
#   sudo bash server-setup.sh update     Fetches the newest published site now.
#   sudo bash server-setup.sh uninstall  Removes the nginx site, updater and service. Saved submissions are kept.
#
# The site itself is built by the repository's workflow and published on the
# "deploy" branch. This server checks that branch every three minutes and
# switches to a new version only after the download has been verified.
#
# The mailbox password is typed on the server, hidden, and stored only in
# /etc/bw-forms/password (readable by root and the service account).
# It is never printed, logged, or sent anywhere except the mail server.
set -euo pipefail

REPO="${REPO:-Sheldon-1997/booksworldwide}"
RAW="https://raw.githubusercontent.com/${REPO}/deploy"
DOMAIN="${DOMAIN:-booksworldwide.net}"
WWW="www.${DOMAIN}"
MAILBOX="${MAILBOX:-info@booksworldwide.net}"
PORT="${PORT:-8791}"

SITE_DIR=/srv/booksworldwide
APP_DIR=/opt/bw-forms
DATA_DIR=/var/lib/bw-forms
CONF_DIR=/etc/bw-forms
SERVICE_USER=bwforms
ACME_ROOT=/var/www/bw-acme
NGINX_SITE=/etc/nginx/conf.d/booksworldwide.conf
UPDATER=/usr/local/bin/bw-site-update

say() { printf '\n== %s\n' "$*"; }
fail() { printf '\nSTOPPED: %s\n' "$*" >&2; exit 1; }
need_root() { [ "$(id -u)" -eq 0 ] || fail "Run this with sudo or as root."; }
have() { command -v "$1" >/dev/null 2>&1; }

inspect() {
  say "System"
  ( . /etc/os-release 2>/dev/null && echo "${PRETTY_NAME:-unknown}" ) || echo "unknown system"
  free -m 2>/dev/null | awk 'NR==2 {print "memory: " $2 " MB total, " $7 " MB available"}'
  df -h / 2>/dev/null | awk 'NR==2 {print "disk /: " $4 " free of " $2}'
  echo "python3: $(python3 --version 2>&1 || echo missing)"
  say "Addresses"
  hostname -I 2>/dev/null || true
  say "Who listens on the web ports and on $PORT"
  (ss -ltnp 2>/dev/null || netstat -ltnp 2>/dev/null) | grep -E ":(80|443|${PORT})[[:space:]]" || echo "nothing"
  say "nginx"
  have nginx && nginx -v 2>&1 | head -1 || echo "nginx: not installed"
  if [ -d /etc/nginx ]; then
    for site in /etc/nginx/sites-enabled/* /etc/nginx/conf.d/*.conf; do
      [ -e "$site" ] || continue
      echo "site $(basename "$site"): $(grep -hsE "^[[:space:]]*server_name[[:space:]]" "$site" | tr -s ' ' | sed 's/^ //' | sort -u | tr '\n' ' ')"
    done
  fi
  say "Certificates"
  if have certbot; then ls /etc/letsencrypt/live 2>/dev/null | grep -v README || echo "none yet"; else echo "certbot: not installed"; fi
  say "Where the domain points"
  for name in "$DOMAIN" "$WWW"; do echo "$name -> $(getent hosts "$name" | awk '{print $1}' | tr '\n' ' ') (name servers say: $(points_at "$name"))"; done
  say "Can this server reach the mail server"
  python3 - <<'PY' || true
import socket
for host, port in (("smtpout.secureserver.net", 465), ("smtp.titan.email", 465)):
    try:
        socket.create_connection((host, port), timeout=8).close()
        print("%s:%s reachable" % (host, port))
    except Exception as error:
        print("%s:%s NOT reachable (%s)" % (host, port, type(error).__name__))
PY
}

write_updater() {
  cat > "$UPDATER" <<SH
#!/usr/bin/env bash
# Fetches the newest published site and switches to it once it is verified.
set -euo pipefail
RAW="$RAW"
SITE_DIR="$SITE_DIR"
APP_DIR="$APP_DIR"
NEW=\$(curl -fsSL --max-time 30 "\$RAW/VERSION" 2>/dev/null | tr -cd 'A-Za-z0-9._-' || true)
OLD=\$(cat "\$SITE_DIR/.version" 2>/dev/null || echo none)
[ -n "\$NEW" ] || exit 0
[ "\$NEW" != "\$OLD" ] || exit 0
TMP=\$(mktemp -d)
trap 'rm -rf "\$TMP"' EXIT
curl -fsSL --max-time 300 -o "\$TMP/site.tar.gz" "\$RAW/site.tar.gz"
curl -fsSL --max-time 30 -o "\$TMP/site.tar.gz.sha256" "\$RAW/site.tar.gz.sha256"
( cd "\$TMP" && sha256sum -c site.tar.gz.sha256 >/dev/null ) || { echo "\$(date) download for \$NEW did not verify; keeping \$OLD"; exit 1; }
mkdir -p "\$SITE_DIR/releases/\$NEW"
tar -xzf "\$TMP/site.tar.gz" -C "\$SITE_DIR/releases/\$NEW"
[ -s "\$SITE_DIR/releases/\$NEW/index.html" ] || { echo "\$(date) \$NEW has no home page; keeping \$OLD"; rm -rf "\$SITE_DIR/releases/\$NEW"; exit 1; }
chmod -R a+rX "\$SITE_DIR/releases/\$NEW"
ln -sfn "releases/\$NEW" "\$SITE_DIR/current.new"
mv -Tf "\$SITE_DIR/current.new" "\$SITE_DIR/current"
echo "\$NEW" > "\$SITE_DIR/.version"
# The forms service is updated the same way when it is installed.
if [ -d "\$APP_DIR" ] && curl -fsSL --max-time 60 -o "\$TMP/bw_forms.py" "\$RAW/bw_forms.py" && python3 -m py_compile "\$TMP/bw_forms.py" 2>/dev/null; then
  if ! cmp -s "\$TMP/bw_forms.py" "\$APP_DIR/bw_forms.py"; then
    install -m 0644 "\$TMP/bw_forms.py" "\$APP_DIR/bw_forms.py"
    systemctl restart bw-forms 2>/dev/null || true
  fi
fi
# Keep the three newest versions.
ls -1dt "\$SITE_DIR"/releases/*/ 2>/dev/null | tail -n +4 | xargs -r rm -rf
echo "\$(date) site updated \$OLD -> \$NEW"
SH
  chmod 0755 "$UPDATER"
}

nginx_http_config() {
  cat <<CONF
# booksworldwide.net (written by server-setup.sh)
server {
    listen 80;
    listen [::]:80;
    server_name $DOMAIN $WWW;
$(site_locations)
}
CONF
}

nginx_https_config() {
  local live="/etc/letsencrypt/live/$DOMAIN"
  cat <<CONF
# booksworldwide.net (written by server-setup.sh)
server {
    listen 80;
    listen [::]:80;
    server_name $DOMAIN $WWW;
    location /.well-known/acme-challenge/ { root $ACME_ROOT; }
    location / { return 301 https://$WWW\$request_uri; }
}
server {
    listen 443 ssl;
    listen [::]:443 ssl;
    server_name $DOMAIN;
    ssl_certificate $live/fullchain.pem;
    ssl_certificate_key $live/privkey.pem;
    return 301 https://$WWW\$request_uri;
}
server {
    listen 443 ssl;
    listen [::]:443 ssl;
    server_name $WWW;
    ssl_certificate $live/fullchain.pem;
    ssl_certificate_key $live/privkey.pem;
    add_header Strict-Transport-Security "max-age=15552000" always;
$(site_locations)
}
CONF
}

site_locations() {
  cat <<CONF
    root $SITE_DIR/current;
    index index.html;
    charset utf-8;
    client_max_body_size 30m;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    gzip on;
    gzip_types text/css application/javascript application/json image/svg+xml text/plain text/xml application/xml text/x-component;

    location /.well-known/acme-challenge/ { root $ACME_ROOT; }

    # Forms and the private review links are answered by the forms service.
    location /api/ {
        proxy_pass http://127.0.0.1:$PORT;
        proxy_set_header Host \$host;
        proxy_set_header X-Real-IP \$remote_addr;
        proxy_read_timeout 120s;
        proxy_send_timeout 120s;
    }

    location /_next/static/ { expires 1y; add_header Cache-Control "public, immutable"; try_files \$uri =404; }
    location /covers/ { expires 30d; try_files \$uri =404; }
    location ~ \.rsc\$ { default_type text/x-component; add_header Cache-Control "no-cache"; try_files \$uri =404; }
    location = /shipping { return 301 /network; }

    # Clean addresses: /about is served from about.html.
    location / { try_files \$uri \$uri.html \$uri/index.html =404; }
    error_page 404 /404.html;
CONF
}

reload_nginx() {
  if nginx -t >/dev/null 2>&1; then systemctl reload nginx; return 0; fi
  nginx -t || true
  return 1
}

install_site() {
  need_root
  have nginx || fail "nginx is not installed on this server."
  have curl || fail "curl is not installed on this server."
  say "Site folder and updater"
  mkdir -p "$SITE_DIR/releases" "$ACME_ROOT"
  write_updater
  "$UPDATER" || true
  [ -e "$SITE_DIR/current/index.html" ] || fail "The published site could not be downloaded from $RAW"
  cat > /etc/systemd/system/bw-site-update.service <<UNIT
[Unit]
Description=Books Worldwide site update
After=network-online.target
[Service]
Type=oneshot
ExecStart=$UPDATER
UNIT
  cat > /etc/systemd/system/bw-site-update.timer <<'UNIT'
[Unit]
Description=Books Worldwide site update every 3 minutes
[Timer]
OnBootSec=2min
OnUnitActiveSec=3min
[Install]
WantedBy=timers.target
UNIT
  systemctl daemon-reload
  systemctl enable --now bw-site-update.timer >/dev/null
  say "nginx site"
  local backup=""
  if [ -e "$NGINX_SITE" ]; then backup="$(mktemp)"; cp "$NGINX_SITE" "$backup"; fi
  if [ -e "/etc/letsencrypt/live/$DOMAIN/fullchain.pem" ]; then nginx_https_config > "$NGINX_SITE"; else nginx_http_config > "$NGINX_SITE"; fi
  if ! reload_nginx; then
    if [ -n "$backup" ]; then cp "$backup" "$NGINX_SITE"; else rm -f "$NGINX_SITE"; fi
    nginx -t >/dev/null 2>&1 && systemctl reload nginx || true
    fail "nginx did not accept the new site, so it was removed again. Nothing else was changed."
  fi
  echo "version $(cat "$SITE_DIR/.version")"
  # nginx reloads in the background; give the new workers a moment before asking.
  sleep 2
  curl -s -o /dev/null -w "this server answers for $WWW: %{http_code} (expect 200 or 301)\n" -H "Host: $WWW" http://127.0.0.1/ || true
}

install_forms() {
  need_root
  have python3 || fail "python3 is not installed on this server."
  say "Forms service"
  id "$SERVICE_USER" >/dev/null 2>&1 || useradd --system --home "$DATA_DIR" --shell /usr/sbin/nologin "$SERVICE_USER"
  mkdir -p "$APP_DIR" "$DATA_DIR" "$CONF_DIR"
  curl -fsSL --max-time 60 -o "$APP_DIR/bw_forms.py" "$RAW/bw_forms.py"
  python3 -m py_compile "$APP_DIR/bw_forms.py" || fail "The downloaded service file is not valid."
  chown -R "$SERVICE_USER":"$SERVICE_USER" "$DATA_DIR"
  chmod 0700 "$DATA_DIR"
  chown root:"$SERVICE_USER" "$CONF_DIR"
  chmod 0750 "$CONF_DIR"
  cat > /etc/systemd/system/bw-forms.service <<UNIT
[Unit]
Description=Books Worldwide forms service
After=network-online.target
[Service]
User=$SERVICE_USER
Group=$SERVICE_USER
Environment=FORMS_BIND=127.0.0.1
Environment=FORMS_PORT=$PORT
Environment=PUBLIC_ORIGIN=https://$WWW
Environment=ALLOWED_ORIGINS=https://$WWW,https://$DOMAIN
Environment=SMTP_USER=$MAILBOX
Environment=SMTP_PASS_FILE=$CONF_DIR/password
Environment=DATA_DIR=$DATA_DIR
ExecStart=/usr/bin/env python3 $APP_DIR/bw_forms.py
Restart=always
RestartSec=5
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=full
ProtectHome=true
ReadWritePaths=$DATA_DIR
[Install]
WantedBy=multi-user.target
UNIT
  systemctl daemon-reload
  systemctl enable bw-forms >/dev/null
  systemctl restart bw-forms
  sleep 2
  systemctl is-active --quiet bw-forms || fail "The forms service did not start. See: journalctl -u bw-forms -n 30"
  curl -s --max-time 10 "http://127.0.0.1:$PORT/api/health" && echo
  if [ -s "$CONF_DIR/password" ]; then
    mailbox_check
  else
    echo "No mailbox password yet. Submissions are saved and their emails wait in the queue."
    echo "Type it with: sudo bash server-setup.sh password"
  fi
}

mailbox_check() {
  say "Mailbox sign-in"
  if sudo -u "$SERVICE_USER" env SMTP_USER="$MAILBOX" SMTP_PASS_FILE="$CONF_DIR/password" DATA_DIR="$DATA_DIR" python3 "$APP_DIR/bw_forms.py" check; then
    echo "Ready. Send a test with: sudo bash server-setup.sh test-mail"
  else
    echo "The mailbox did not accept the sign-in. Submissions are still saved and wait in the queue."
    echo "To type the password again: sudo bash server-setup.sh password"
  fi
}

set_password() {
  need_root
  id "$SERVICE_USER" >/dev/null 2>&1 || fail "Run 'forms' first."
  mkdir -p "$CONF_DIR"
  printf '\nType the password of the mailbox %s (nothing is shown while typing), then press Enter:\n' "$MAILBOX"
  IFS= read -rs secret < /dev/tty || fail "The password could not be read. Run this in a terminal."
  [ -n "$secret" ] || fail "No password was typed. Nothing was changed."
  ( umask 077; printf '%s\n' "$secret" > "$CONF_DIR/password.new" )
  unset secret
  chown root:"$SERVICE_USER" "$CONF_DIR/password.new"
  chmod 0640 "$CONF_DIR/password.new"
  mv -f "$CONF_DIR/password.new" "$CONF_DIR/password"
  echo "Saved."
  systemctl restart bw-forms
  sleep 2
  mailbox_check
}

check() {
  local scheme=http port=80 asset rsc
  if [ -e "$NGINX_SITE" ] && grep -q "listen 443" "$NGINX_SITE"; then scheme=https; port=443; fi
  say "What this server answers for $scheme://$WWW"
  asset="$(cd "$SITE_DIR/current" 2>/dev/null && find _next/static -type f -name '*.js' 2>/dev/null | sort | head -1 || true)"
  for path in / /books /fiction /nonfiction /childrens /about /contact /distribution /network /faq /returns /privacy /review \
      /covers/harbor-of-borrowed-light.webp /covers/harbor-of-borrowed-light-back.webp /covers/3d/harbor-of-borrowed-light-front.webp \
      /books.rsc ${asset:+/$asset} /robots.txt /sitemap.xml /favicon.svg /shipping /no-such-page /api/health; do
    printf '%-58s %s\n' "$path" "$(curl -s -o /dev/null --max-time 15 -w '%{http_code}  %{content_type}  %{size_download} bytes' --resolve "$WWW:$port:127.0.0.1" "$scheme://$WWW$path" || true)"
  done
  echo "expected: 200 everywhere, except /shipping 301 and /no-such-page 404; /api/health needs the forms service"
  if [ "$scheme" = https ]; then
    printf '%-58s %s\n' "http://$WWW/" "$(curl -s -o /dev/null --max-time 15 -w '%{http_code} -> %{redirect_url}' -H "Host: $WWW" http://127.0.0.1/ || true)"
    printf '%-58s %s\n' "https://$DOMAIN/" "$(curl -s -o /dev/null --max-time 15 -w '%{http_code} -> %{redirect_url}' --resolve "$DOMAIN:443:127.0.0.1" "https://$DOMAIN/" || true)"
  fi
}

# The address a name points at. Asks the domain's own name servers when it
# can, so a record changed a moment ago is seen without waiting for caches.
points_at() {
  local name="$1" ns="" target=""
  if have dig; then
    ns="$(dig +short NS "$DOMAIN" 2>/dev/null | head -1 || true)"
    if [ -n "$ns" ]; then
      target="$(dig +short A "$name" "@$ns" 2>/dev/null | grep -E '^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$' | head -1 || true)"
    fi
  fi
  [ -n "$target" ] || target="$(getent ahostsv4 "$name" 2>/dev/null | awk '{print $1}' | head -1 || true)"
  printf '%s' "$target"
}

install_ssl() {
  need_root
  have certbot || fail "certbot is not installed on this server."
  [ -e "$NGINX_SITE" ] || fail "Run 'site' first."
  local here name target
  here="$(hostname -I 2>/dev/null | tr ' ' '\n' | grep -v '^$' || true)"
  for name in "$DOMAIN" "$WWW"; do
    target="$(points_at "$name")"
    echo "$name -> ${target:-nothing}"
    echo "$here" | grep -qx "$target" || fail "$name points at ${target:-nothing}, not at this server yet. Change the DNS records first, wait a minute, then run 'ssl' again."
  done
  say "Certificate"
  mkdir -p "$ACME_ROOT"
  # The deploy hook makes nginx pick up each renewed certificate.
  certbot certonly --webroot -w "$ACME_ROOT" -d "$DOMAIN" -d "$WWW" --agree-tos --register-unsafely-without-email --non-interactive --keep-until-expiring --deploy-hook "systemctl reload nginx"
  local backup
  backup="$(mktemp)"; cp "$NGINX_SITE" "$backup"
  nginx_https_config > "$NGINX_SITE"
  if ! reload_nginx; then cp "$backup" "$NGINX_SITE"; systemctl reload nginx || true; fail "nginx did not accept the https site; the http site was restored."; fi
  sleep 1
  curl -s -o /dev/null -w "https://$WWW/ : %{http_code} (expect 200)\n" --resolve "$WWW:443:127.0.0.1" "https://$WWW/" || true
  curl -s -o /dev/null -w "https://$DOMAIN/ : %{http_code} (expect 301)\n" --resolve "$DOMAIN:443:127.0.0.1" "https://$DOMAIN/" || true
}

status() {
  say "Site"
  echo "live version: $(cat "$SITE_DIR/.version" 2>/dev/null || echo none)"
  echo "published version: $(curl -fsSL --max-time 20 "$RAW/VERSION" 2>/dev/null || echo unknown)"
  systemctl is-active bw-site-update.timer 2>/dev/null | sed 's/^/updater timer: /' || true
  say "Forms service"
  systemctl is-active bw-forms 2>/dev/null | sed 's/^/service: /' || true
  curl -s --max-time 10 "http://127.0.0.1:$PORT/api/health" 2>/dev/null && echo || echo "not answering"
  say "nginx"
  [ -e "$NGINX_SITE" ] && grep -cE "listen 443" "$NGINX_SITE" | sed 's/^/https server blocks: /' || echo "site not installed"
}

uninstall() {
  need_root
  systemctl disable --now bw-site-update.timer bw-forms 2>/dev/null || true
  rm -f /etc/systemd/system/bw-site-update.service /etc/systemd/system/bw-site-update.timer /etc/systemd/system/bw-forms.service "$UPDATER" "$NGINX_SITE"
  systemctl daemon-reload
  nginx -t >/dev/null 2>&1 && systemctl reload nginx || true
  echo "Removed. Saved submissions stay in $DATA_DIR and the site files stay in $SITE_DIR."
}

case "${1:-}" in
  inspect) inspect ;;
  site) install_site ;;
  forms) install_forms ;;
  password) set_password ;;
  ssl) install_ssl ;;
  check) check ;;
  status) status ;;
  update) need_root; "$UPDATER" && echo "now on $(cat "$SITE_DIR/.version")" ;;
  test-mail) need_root; sudo -u "$SERVICE_USER" env SMTP_USER="$MAILBOX" SMTP_PASS_FILE="$CONF_DIR/password" DATA_DIR="$DATA_DIR" python3 "$APP_DIR/bw_forms.py" test ;;
  uninstall) uninstall ;;
  *) sed -n '2,14p' "$0" 2>/dev/null || echo "Usage: server-setup.sh inspect|site|forms|password|ssl|check|status|update|test-mail|uninstall"; exit 1 ;;
esac
