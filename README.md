# fhuber7.github.io

Personal academic homepage of Florian Huber, live at https://fhuber7.github.io. Built with [Jekyll](https://jekyllrb.com/) and the [al-folio](https://github.com/alshedivat/al-folio) theme (v1.2, gem-based: `al_folio_core`). This README is excluded from the built site.

## How it is published

Pushing to `main` runs `.github/workflows/deploy.yml`, which builds the site in GitHub Actions and pushes the result to the `gh-pages` branch. GitHub Pages serves `gh-pages`. Do not edit `gh-pages` by hand.

## Where things are

```
.
├── _config.yml                 # site settings (name, URL, theme options)
├── _data/socials.yml           # contact and profile links on the home page
├── _bibliography/papers.bib    # all publications (journal articles, chapters); drives /publications/
├── _pages/
│   ├── about.md                # home page (bio, portrait, selected publications)
│   ├── publications.md         # renders papers.bib, grouped by year
│   ├── working-papers.md       # papers under revision and work in progress
│   ├── research.md             # third-party funding: abstracts, amounts, selected project publications
│   ├── awards.md, phd-students.md, code.md, cv.md
├── assets/css/main.scss        # theme styles plus the University of Salzburg corporate colours
├── assets/img/prof_pic.jpg     # portrait
└── Gemfile, Gemfile.lock       # Ruby dependencies (from the al-folio template)
```

## Editing content

- **New publication:** add a BibTeX entry to `_bibliography/papers.bib` (the record from `https://doi.org/<DOI>` with `Accept: application/x-bibtex` is a good start). Use the print year, add `abbr = {JBES}` for the journal badge, `note = {forthcoming}` while forthcoming, and `selected = {true}` to show it on the home page.
- **Google Scholar citations:** each entry in `papers.bib` has `google_scholar_id`, and `_layouts/bib.liquid` (a copy of the theme layout) shows "Cited by N" after the Bib button, using the counts in `_data/citations.yml`. To refresh the counts, run `python3 bin/update_scholar_citations.py` and commit `_data/citations.yml`. Add `--add-ids` to match new bib entries to the Scholar profile by title. Entries without a match show no count.
- **Other pages:** edit the Markdown files in `_pages/`. The CV repeats awards, rankings, funding and top papers; keep it in sync.

## Previewing locally

Needs Ruby 3.3+ (e.g. Homebrew's `ruby`) and a UTF-8 locale:

```bash
bundle config set --local path vendor/bundle
bundle install
PATH=/opt/homebrew/opt/ruby/bin:$PATH LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 bundle exec jekyll serve --host 127.0.0.1 --port 4000
```

ImageMagick is switched off in `_config.yml` (`imagemagick.enabled: false`), so images are served as they are.
