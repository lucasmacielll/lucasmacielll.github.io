# lucasmacielll.github.io

My personal site. Flask and Jinja2 for authoring, Frozen-Flask to turn it into
flat files, GitHub Pages to serve them.

**Live:** https://lucasmacielll.github.io

## Why Flask on a static host

GitHub Pages doesn't run Python, so Flask isn't the runtime here. It's the build
tool. Routes and templates are written normally, then `python app.py build`
walks every route and writes the HTML to `build/`. That directory is what gets
deployed.

The advantage over hand-writing HTML: project write-ups live in `content.py` as
data, and the project pages are generated from it. Adding a project means adding
a dict, not copying a template.

## Layout

```
.
├── app.py                    routes + the Frozen-Flask freezer
├── content.py                all site copy, as data
├── requirements.txt
├── templates/
│   ├── base.html             head, top bar, footer
│   ├── index.html            front page
│   ├── project.html          one page per project
│   └── 404.html
├── static/
│   ├── css/styles.css
│   └── js/main.js
├── build/                    generated, gitignored
└── .github/workflows/deploy.yml
```

## Running it

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python app.py                      # dev server on http://127.0.0.1:8000
python app.py build                # freeze into build/
```

To check the frozen output the way Pages will serve it:

```bash
cd build && python -m http.server 8000
```

## Deploying

Pushing to `main` triggers `.github/workflows/deploy.yml`, which installs the
dependencies, runs the freeze, and publishes `build/` to Pages. Pages must be
set to **Source: GitHub Actions** in Settings, not to a branch.

`build/` is gitignored on purpose. Generated files don't belong in the history.

## Adding a project

Append a dict to `PROJECTS` in `content.py`. `slug` becomes the URL, and each
entry in `sections` can carry `paragraphs`, `list`, `numbered` and `code`. The
freezer picks it up automatically through the registered generator.
