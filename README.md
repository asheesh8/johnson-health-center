# The Johnson Health Center website

Astro (Node.js 20+) static site.

    npm install
    npm run dev      # local preview
    npm run build    # production build in dist/

## Where things live

- `src/pages/index.astro`: the homepage
- `src/styles/site.css`: design tokens and all styles
- `src/data/i18n.json`: Spanish, French, Nepali and Somali strings (Nepali and Somali need native review)
- `src/content/jobs/`: one Markdown file per job opening (`open: false` hides it)
- `src/content/news/`: one Markdown file per press item
- `public/img/`: logo and photos from the current site
- `scripts/`: generators for the hero scene and the Vermont map

## Not built yet

- Forms are front-end only. Patient intake must hand off to a HIPAA-covered tool (FormDr today); do not post patient details to a generic form handler.
- Donation checkout, CMS dashboard, inner pages.
