# Armor 3 Academy: launch on armor3academy.org

The preview at site.ligadomarketing.com/armor3academy uses # routes.
The folder `armor3academy-site/` is the version for the official domain:
one real page per route and language (English at the root, `/es/`, `/pt/`),
local fonts and photos, `sitemap.xml`, `robots.txt` and `404.html`.

Rebuild after any change to `armor3academy/index.html`:

    node armor3academy/build/build-site.js                 # preview build, noindex
    node armor3academy/build/build-site.js --launch   # launch build: index on, forms to contact@armor3academy.org
    node armor3academy/build/build-site.js --index --endpoint=https://...   # same, with another form endpoint

- `--index` removes noindex and opens robots.txt. Only after Diogo approves the texts.
- `--endpoint` is where the forms POST their JSON (contact, notify, partner, career).
  Without it, forms show the "preview only" message and send nothing.

Host: any static host that serves `folder/index.html` for `/folder/`
(Cloudflare Pages, Netlify). Point the domain DNS to it.
Lighthouse (local, with compression): 100 in all four categories, mobile and desktop.

## Separate delivery (Armor 3 Netlify account)

Both sites are self-contained: no file is loaded from this repository.
- Academy: `node armor3academy/build/build-site.js --launch` writes `armor3academy-site/` (draft badges hidden, indexable, forms to contact@armor3academy.org).
- Risk: `node armor3usa/build/build-site.js --launch` writes `armor3usa-site/`.
Hand each folder over on its own (a zip for Netlify manual deploy, or a push to a repository owned by Armor 3). The Armor 3 account never gets access to this repository.
