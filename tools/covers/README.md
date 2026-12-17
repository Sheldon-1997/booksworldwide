# Sample cover artwork

The sample editions shown on the site are drawn here. Each cover is an original
design with an invented title and no author or publisher name.

    cd tools/covers
    npm install                      # typefaces
    pip install playwright pillow    # drawing needs Chrome and Pillow
    python3 gen.py                   # flat fronts, backs and spines into out/
    python3 render3d.py              # standing book views with spine and pages
    python3 export.py                # web-ready files into public/covers

`covers.py` holds one small drawing function per title plus the list of titles,
categories and back-cover text. After adding or changing a title here, update
`lib/catalog.ts` to match.

When a client title replaces a sample, put the supplied artwork straight into
`public/covers` under the title's slug and leave it unaltered.
