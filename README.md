# Books Worldwide

Source of [booksworldwide.net](https://www.booksworldwide.net): the distribution
site for authors and publishers, with its manuscript submission and contact
forms.

## How it is put together

| Part | Where | What it does |
| --- | --- | --- |
| Website | `app/`, `lib/`, `public/` | Pages, styles and images. Built into plain static files. |
| Forms service | `server/bw_forms.py` | Receives the contact and manuscript forms, stores them, emails the team and serves the private review links. Python standard library only. |
| Server setup | `deploy/server-setup.sh` | Puts the site and the forms service on the web server. |
| Cover artwork | `tools/covers/` | Draws the sample covers shown on the site. |

## Working on the site

    npm install
    npm run dev          # local development
    npm test             # builds the site and checks the result
    npm run preview      # serves the built site at http://127.0.0.1:4173

To try the forms locally, start the service in a second terminal:

    DATA_DIR=/tmp/bw-forms ALLOWED_ORIGINS=http://127.0.0.1:4173 PUBLIC_ORIGIN=http://127.0.0.1:4173 python3 server/bw_forms.py

Submissions are saved in `DATA_DIR`. Without a mailbox password the emails
simply wait in the queue. `python3 server/test_forms.py` runs the service checks.

## Titles and covers

`lib/catalog.ts` lists every title shown on the site. Each title needs these
files in `public/covers`:

    <slug>.webp            front cover
    <slug>-back.webp       back cover
    3d/<slug>-front.webp   standing book, front and spine
    3d/<slug>-back.webp    standing book, back and spine
    3d/<slug>-fore.webp    standing book, front and page edge

The titles currently listed are original sample editions with invented titles
and no author or publisher names. To show a client title, add its entry to
`lib/catalog.ts`, put the supplied cover files in `public/covers`, and restore
wording about distributed titles only for books that were in fact distributed.
Never add a cover that belongs to another publisher.

## Publishing

1. Push to `main`.
2. The workflow in `.github/workflows/publish.yml` builds and checks the site,
   then places the finished files on the `deploy` branch.
3. The web server checks that branch every three minutes and switches to the
   new version once the download has been verified.

Nothing else is needed for an ordinary change.

## The web server

One time, as root on the server:

    curl -fsSL https://raw.githubusercontent.com/Sheldon-1997/booksworldwide/deploy/server-setup.sh -o server-setup.sh
    sudo bash server-setup.sh inspect    # read-only report
    sudo bash server-setup.sh site       # site folder, updater, nginx
    sudo bash server-setup.sh forms      # forms service; submissions are saved from now on
    sudo bash server-setup.sh password   # asks for the mailbox password, hidden; emails start going out
    sudo bash server-setup.sh ssl        # after the domain points at the server
    sudo bash server-setup.sh check      # asks the server for the main pages and files
    sudo bash server-setup.sh status

The mailbox password is typed on the server and stored only there, in
`/etc/bw-forms/password`. It is not in this repository, in the website, or in
any log. Submissions are kept in `/var/lib/bw-forms` on the server. A rejected
manuscript file is deleted 30 days after the decision.
