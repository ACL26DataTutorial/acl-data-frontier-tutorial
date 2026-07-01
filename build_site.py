#!/usr/bin/env python3
from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DECK = Path("/Users/apeters/Documents/acl26_tutorial_deck/codex_ppt_acl26_tutorial")
OUTLINE = DECK / "outline.md"
SPEECH = DECK / "speech.md"
IMAGES = DECK / "origin_image"
ASSETS = ROOT / "assets"
THUMBS = ASSETS / "slides"


SECTION_RANGES = [
    ("Opening", 1, 5, "Frame the tutorial and establish the data-lifecycle reading protocol."),
    ("Part 1 · Data-Centric View", 6, 22, "Why data choices act as model-building interventions."),
    ("Part 2 · Selection & Curation", 23, 70, "How to choose, filter, deduplicate, balance, and evaluate valuable data."),
    ("Part 3 · Data Synthesis", 71, 118, "How to create missing data with generators, verifiers, and feedback loops."),
    ("Part 4 · Tools & Platforms", 119, 136, "How to make data recipes executable, inspectable, and reproducible."),
    ("Conclusion & Q&A", 137, 142, "Takeaways, decision matrix, reading map, and discussion."),
]

FEATURED_SLIDES = [1, 3, 10, 24, 37, 57, 71, 91, 95, 114, 124, 130, 139]
PPTX_URL = "https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial/releases/download/v1.0/codex_ppt_acl26_tutorial.pptx"


def parse_outline() -> list[dict]:
    text = OUTLINE.read_text(encoding="utf-8")
    pattern = re.compile(r"^## Slide (\d+): (.*?)\n(.*?)(?=\n## Slide \d+:|\Z)", re.S | re.M)
    slides = []
    for match in pattern.finditer(text):
        n = int(match.group(1))
        title = match.group(2).strip()
        body = match.group(3)
        points_match = re.search(r"- Key points:\n(.*?)(?=\n- [A-Z][^:\n]+:|\Z)", body, re.S)
        points = []
        if points_match:
            points = [
                re.sub(r"^\s*-\s*", "", line).strip()
                for line in points_match.group(1).splitlines()
                if line.strip().startswith("-")
            ]
        slides.append({"n": n, "title": title, "points": points[:3]})
    return slides


def parse_speech() -> dict[int, str]:
    text = SPEECH.read_text(encoding="utf-8")
    pattern = re.compile(r"^## Slide (\d+): .*?\n\n(.*?)(?=\n## Slide \d+:|\Z)", re.S | re.M)
    result = {}
    for match in pattern.finditer(text):
        paras = [p.strip() for p in match.group(2).strip().split("\n\n") if p.strip()]
        result[int(match.group(1))] = "\n\n".join(paras)
    return result


def section_for_slide(n: int) -> str:
    for name, start, end, _ in SECTION_RANGES:
        if start <= n <= end:
            return name
    return "Deck"


def make_thumb(src: Path, dst: Path) -> None:
    try:
        from PIL import Image
    except Exception as exc:  # pragma: no cover - runtime dependency check
        raise SystemExit("Pillow is required to build thumbnails: python3 -m pip install Pillow") from exc

    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = im.convert("RGB")
        im.thumbnail((960, 540))
        im.save(dst, "WEBP", quality=72, method=6)


def build_assets(slides: list[dict]) -> None:
    THUMBS.mkdir(parents=True, exist_ok=True)
    for slide in slides:
        n = slide["n"]
        src = IMAGES / f"slide_{n:02d}.png"
        if not src.exists():
            src = IMAGES / f"slide_{n}.png"
        dst = THUMBS / f"slide_{n:03d}.webp"
        if src.exists():
            make_thumb(src, dst)

    shutil.copyfile(SPEECH, ASSETS / "speech.md")
    shutil.copyfile(OUTLINE, ASSETS / "outline.md")


def render_points(points: list[str]) -> str:
    if not points:
        return ""
    return "<ul>" + "".join(f"<li>{html.escape(p)}</li>" for p in points) + "</ul>"


def render_index(slides: list[dict], speech: dict[int, str]) -> str:
    slides_json = json.dumps(
        [
            {
                "n": s["n"],
                "title": s["title"],
                "section": section_for_slide(s["n"]),
                "points": s["points"],
                "image": f"assets/slides/slide_{s['n']:03d}.webp",
                "script": speech.get(s["n"], ""),
            }
            for s in slides
        ],
        ensure_ascii=False,
    )
    featured = [s for s in slides if s["n"] in FEATURED_SLIDES]
    section_cards = "\n".join(
        f"""
        <article class="section-card">
          <div class="section-meta">{start:03d}-{end:03d}</div>
          <h3>{html.escape(name)}</h3>
          <p>{html.escape(desc)}</p>
        </article>
        """
        for name, start, end, desc in SECTION_RANGES
    )
    featured_cards = "\n".join(
        f"""
        <article class="slide-card">
          <a href="#slide-{s['n']}" aria-label="Open slide {s['n']}">
            <img src="assets/slides/slide_{s['n']:03d}.webp" alt="Slide {s['n']}: {html.escape(s['title'])}" loading="lazy">
          </a>
          <div class="slide-card-body">
            <span>Slide {s['n']:03d}</span>
            <h3>{html.escape(s['title'])}</h3>
            {render_points(s['points'][:2])}
          </div>
        </article>
        """
        for s in featured
    )
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>The Data Frontier for LLMs · ACL Tutorial</title>
  <meta name="description" content="ACL tutorial website for The Data Frontier for Large Language Models: Selection, Synthesis, and Tools.">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header class="site-header">
    <a class="brand" href="#top">Data Frontier</a>
    <nav aria-label="Primary">
      <a href="#roadmap">Roadmap</a>
      <a href="#featured">Featured</a>
      <a href="#slides">Slides</a>
      <a href="#materials">Materials</a>
    </nav>
  </header>

  <main id="top">
    <section class="hero">
      <div class="hero-copy">
        <p class="eyebrow">ACL Tutorial · 3 hours · 142 slides</p>
        <h1>The Data Frontier for Large Language Models</h1>
        <p class="dek">Selection, synthesis, and tools as one data-centric stack for building, evaluating, and improving LLMs.</p>
        <div class="hero-actions">
          <a class="button primary" href="#slides">Browse slides</a>
          <a class="button" href="assets/speech.md">Read speaker script</a>
        </div>
      </div>
      <div class="hero-preview" aria-label="Slide preview">
        <img src="assets/slides/slide_001.webp" alt="Title slide preview">
        <img src="assets/slides/slide_124.webp" alt="DataFlow slide preview">
        <img src="assets/slides/slide_139.webp" alt="Decision matrix slide preview">
      </div>
    </section>

    <section class="metrics" aria-label="Tutorial facts">
      <div><strong>142</strong><span>slides</span></div>
      <div><strong>5</strong><span>parts</span></div>
      <div><strong>3</strong><span>hours</span></div>
      <div><strong>1</strong><span>data lifecycle</span></div>
    </section>

    <section id="roadmap" class="band">
      <div class="section-heading">
        <p class="eyebrow">Roadmap</p>
        <h2>From data decisions to reproducible pipelines</h2>
      </div>
      <div class="section-grid">{section_cards}</div>
    </section>

    <section id="featured" class="band">
      <div class="section-heading">
        <p class="eyebrow">Representative slides</p>
        <h2>Key points in the tutorial arc</h2>
      </div>
      <div class="featured-grid">{featured_cards}</div>
    </section>

    <section id="slides" class="band">
      <div class="section-heading split">
        <div>
          <p class="eyebrow">Full gallery</p>
          <h2>Browse all 142 slides</h2>
        </div>
        <label class="search">
          <span>Search</span>
          <input id="slide-search" type="search" placeholder="DataFlow, CaCo, agent, selection...">
        </label>
      </div>
      <div id="slide-gallery" class="gallery"></div>
    </section>

    <section id="materials" class="band materials">
      <div class="section-heading">
        <p class="eyebrow">Materials</p>
        <h2>Reusable tutorial assets</h2>
      </div>
      <div class="material-list">
        <a href="assets/speech.md"><strong>Speaker script</strong><span>Full read-aloud notes for 142 slides.</span></a>
        <a href="assets/outline.md"><strong>Detailed outline</strong><span>Slide-by-slide structure and visual intent.</span></a>
        <a href="{PPTX_URL}" rel="noreferrer"><strong>Download PPTX</strong><span>Full 142-slide deck with speaker notes, hosted as a GitHub Release asset.</span></a>
      </div>
      <p class="note">The full PPTX is about 183 MB and is hosted as a GitHub Release asset to avoid GitHub's normal 100 MB repository file limit.</p>
    </section>
  </main>

  <dialog id="slide-dialog">
    <button id="dialog-close" class="dialog-close" aria-label="Close">×</button>
    <img id="dialog-image" alt="">
    <div class="dialog-copy">
      <p id="dialog-section" class="eyebrow"></p>
      <h2 id="dialog-title"></h2>
      <div id="dialog-points"></div>
      <details>
        <summary>Speaker script</summary>
        <p id="dialog-script"></p>
      </details>
    </div>
  </dialog>

  <script>window.SLIDES = {slides_json};</script>
  <script src="script.js"></script>
</body>
</html>
"""


def main() -> None:
    slides = parse_outline()
    speech = parse_speech()
    if len(slides) != 142:
        raise SystemExit(f"Expected 142 slides, found {len(slides)}")
    ASSETS.mkdir(exist_ok=True)
    build_assets(slides)
    (ROOT / "index.html").write_text(render_index(slides, speech), encoding="utf-8")
    print(f"Built site with {len(slides)} slides at {ROOT}")


if __name__ == "__main__":
    main()
