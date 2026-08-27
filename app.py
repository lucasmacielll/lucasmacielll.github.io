"""Flask app for lucasmacielll.github.io.

Two modes:

    python app.py          run the dev server on :8000
    python app.py build    freeze the whole site into build/

GitHub Pages only serves static files, so the build step is what actually
gets deployed. Flask and Jinja2 are the authoring tools, not the runtime.
"""

import sys
from pathlib import Path

from flask import Flask, abort, render_template
from flask_frozen import Freezer

import content

app = Flask(__name__)

BUILD_DIR = Path(__file__).parent / "build"

app.config["FREEZER_DESTINATION"] = str(BUILD_DIR)
app.config["FREEZER_REMOVE_EXTRA_FILES"] = True
# Pages is served from the domain root, so root-relative URLs are correct.
app.config["FREEZER_RELATIVE_URLS"] = False

PROJECTS_BY_SLUG = {p["slug"]: p for p in content.PROJECTS}


@app.context_processor
def inject_globals():
    return {"profile": content.PROFILE}


@app.route("/")
def index():
    return render_template(
        "index.html",
        tracks=content.TRACKS,
        projects=content.PROJECTS,
        earlier=content.EARLIER,
        now=content.NOW,
    )


@app.route("/projects/<slug>/")
def project(slug):
    item = PROJECTS_BY_SLUG.get(slug)
    if item is None:
        abort(404)
    index_of = content.PROJECTS.index(item)
    nxt = content.PROJECTS[(index_of + 1) % len(content.PROJECTS)]
    return render_template("project.html", project=item, nxt=nxt)


@app.route("/404.html")
def not_found():
    return render_template("404.html")


freezer = Freezer(app)


@freezer.register_generator
def project():
    for item in content.PROJECTS:
        yield {"slug": item["slug"]}


def build():
    freezer.freeze()
    # Stops Pages from running the output through Jekyll.
    (BUILD_DIR / ".nojekyll").touch()
    pages = sorted(p.relative_to(BUILD_DIR) for p in BUILD_DIR.rglob("*.html"))
    print(f"Froze {len(pages)} pages into {BUILD_DIR}/")
    for page in pages:
        print(f"  {page}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "build":
        build()
    else:
        app.run(host="127.0.0.1", port=8000, debug=True)
