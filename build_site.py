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
IMAGES = DECK / "origin_image"
ASSETS = ROOT / "assets"
EXAMPLES = ASSETS / "examples"

PPTX_URL = "https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial/releases/download/v1.0/codex_ppt_acl26_tutorial.pptx"
REPO_URL = "https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial"
PAGES_URL = "https://acl26datatutorial.github.io/acl-data-frontier-tutorial/"

AUTHORS = [
    {
        "name": "Lijun Wu",
        "role": "Data value, reasoning data, and evaluation",
        "affiliation": "Tutorial presenter",
        "link": "https://scholar.google.com/scholar?q=Lijun+Wu+OpenDataArena+CaCo+MMFineReason",
        "initials": "LW",
    },
    {
        "name": "Wentao Zhang",
        "role": "Executable data workflows and DataFlow",
        "affiliation": "Tutorial presenter",
        "link": "https://scholar.google.com/scholar?q=Wentao+Zhang+DataFlow",
        "initials": "WZ",
    },
    {
        "name": "Conghui He",
        "role": "Document parsing, OpenDataLab, and multimodal data",
        "affiliation": "Tutorial presenter",
        "link": "https://scholar.google.com/scholar?q=Conghui+He+MinerU+OpenDataLab+OmniDocBench",
        "initials": "CH",
    },
]

SCHEDULE = [
    ("00:00-00:10", "Opening and tutorial reading protocol"),
    ("00:10-00:35", "Part 1: data-centric view of LLM development"),
    ("00:35-01:35", "Part 2: advanced data selection and curation"),
    ("01:35-02:35", "Part 3: data synthesis for high-quality gaps"),
    ("02:35-02:55", "Part 4: tools, platforms, and reproducible data work"),
    ("02:55-03:00", "Takeaways and Q&A"),
]

OUTLINE_SECTIONS = [
    ("Motivation", "Data is treated as a training signal, not just a corpus."),
    ("Selection", "Quality, deduplication, diversity, safety, and target relevance are measured as data interventions."),
    ("Synthesis", "Synthetic instruction, reasoning, multimodal, and agent data are useful only with validators."),
    ("Tools", "DataFlow, MinerU, OpenDataLab, and OpenDataArena make data recipes executable and inspectable."),
    ("Takeaways", "Choose the data method by first diagnosing the data problem."),
]

EXAMPLE_SLIDES = [
    10,
    37,
    91,
    95,
    114,
    124,
    130,
    139,
]

BIBTEX = """@inproceedings{wu2026datafrontier,
  title     = {The Data Frontier for Large Language Models: Selection, Synthesis, and Tools},
  author    = {Wu, Lijun and Zhang, Wentao and He, Conghui},
  booktitle = {Tutorial at the Annual Meeting of the Association for Computational Linguistics},
  year      = {2026},
  url       = {https://acl26datatutorial.github.io/acl-data-frontier-tutorial/}
}"""


def parse_outline() -> dict[int, dict]:
    text = OUTLINE.read_text(encoding="utf-8")
    pattern = re.compile(r"^## Slide (\d+): (.*?)\n(.*?)(?=\n## Slide \d+:|\Z)", re.S | re.M)
    slides = {}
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
        slides[n] = {"n": n, "title": title, "points": points[:3]}
    return slides


def make_example_image(src: Path, dst: Path) -> None:
    try:
        from PIL import Image
    except Exception as exc:  # pragma: no cover
        raise SystemExit("Pillow is required: python3 -m pip install Pillow") from exc

    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = im.convert("RGB")
        im.thumbnail((1120, 630))
        im.save(dst, "WEBP", quality=78, method=6)


def build_assets(slides: dict[int, dict]) -> None:
    if EXAMPLES.exists():
        shutil.rmtree(EXAMPLES)
    EXAMPLES.mkdir(parents=True, exist_ok=True)

    for n in EXAMPLE_SLIDES:
        src = IMAGES / f"slide_{n:02d}.png"
        if not src.exists():
            src = IMAGES / f"slide_{n}.png"
        if not src.exists():
            raise SystemExit(f"Missing slide image: {n}")
        make_example_image(src, EXAMPLES / f"slide_{n:03d}.webp")

    # Remove older full-gallery artifacts if the previous site generated them.
    old_slides = ASSETS / "slides"
    if old_slides.exists():
        shutil.rmtree(old_slides)
    for stale in [ASSETS / "speech.md", ASSETS / "outline.md"]:
        if stale.exists():
            stale.unlink()


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def render_author_cards() -> str:
    return "\n".join(
        f"""
        <article class="author-card">
          <a class="avatar avatar-{i}" href="{esc(author['link'])}" target="_blank" rel="noreferrer">{esc(author['initials'])}</a>
          <h3><a href="{esc(author['link'])}" target="_blank" rel="noreferrer">{esc(author['name'])}</a></h3>
          <p class="affiliation">{esc(author['affiliation'])}</p>
          <p>{esc(author['role'])}</p>
        </article>
        """
        for i, author in enumerate(AUTHORS, start=1)
    )


def render_schedule() -> str:
    return "\n".join(
        f"""
        <div class="schedule-row">
          <time>{esc(time)}</time>
          <span>{esc(topic)}</span>
        </div>
        """
        for time, topic in SCHEDULE
    )


def render_outline() -> str:
    return "\n".join(
        f"""
        <li>
          <strong>{esc(title)}</strong>
          <span>{esc(desc)}</span>
        </li>
        """
        for title, desc in OUTLINE_SECTIONS
    )


def render_examples(slides: dict[int, dict]) -> str:
    cards = []
    for n in EXAMPLE_SLIDES:
        slide = slides[n]
        points = "".join(f"<li>{esc(p)}</li>" for p in slide["points"][:2])
        cards.append(
            f"""
            <article class="example-card">
              <img src="assets/examples/slide_{n:03d}.webp" alt="Slide {n}: {esc(slide['title'])}" loading="lazy">
              <div>
                <p class="slide-label">Example slide {n}</p>
                <h3>{esc(slide['title'])}</h3>
                <ul>{points}</ul>
              </div>
            </article>
            """
        )
    return "\n".join(cards)


def render_index(slides: dict[int, dict]) -> str:
    bibtex_json = json.dumps(BIBTEX)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="ACL tutorial: The Data Frontier for Large Language Models.">
  <title>The Data Frontier for Large Language Models</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main>
    <section class="hero">
      <div class="container hero-inner">
        <p class="venue">ACL 2026 Tutorial</p>
        <h1>The Data Frontier for Large Language Models</h1>
        <p class="subtitle">Selection, Synthesis, and Tools</p>

        <div class="authors">
          {render_author_cards()}
        </div>

        <div class="buttons">
          <a class="button primary" href="{PPTX_URL}">Download Slides</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container narrow">
        <h2>Abstract</h2>
        <p>
          Modern LLM capability is increasingly shaped by data decisions: which examples to select, which missing behaviors to synthesize, and how to make those data recipes repeatable. This tutorial presents data selection, data synthesis, and open-source tooling as one connected lifecycle rather than as isolated preprocessing steps.
        </p>
        <p>
          The tutorial covers representative work on pretraining mixtures, curation, deduplication, data value, instruction and reasoning synthesis, preference data, multimodal and agent data, and reproducible infrastructure. The goal is to help attendees diagnose model failures as data problems and choose evidence-driven interventions.
        </p>
      </div>
    </section>

    <section class="section alt">
      <div class="container two-col">
        <div>
          <h2>Schedule</h2>
          <div class="schedule">
            {render_schedule()}
          </div>
        </div>
        <div>
          <h2>Outline</h2>
          <ol class="outline">
            {render_outline()}
          </ol>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>Representative Examples</h2>
        <p class="section-intro">A few pages from the deck illustrate the main arc: lifecycle framing, selection, verified synthesis, agent data, tools, and the final decision matrix.</p>
        <div class="examples">
          {render_examples(slides)}
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="container narrow">
        <h2>BibTeX</h2>
        <pre><code>{esc(BIBTEX)}</code></pre>
      </div>
    </section>
  </main>

  <footer>
    <div class="container">
      <span>ACL 2026 Tutorial</span>
      <a href="{PAGES_URL}">Website</a>
    </div>
  </footer>

  <script>
    window.TUTORIAL_BIBTEX = {bibtex_json};
  </script>
</body>
</html>
"""


def main() -> None:
    slides = parse_outline()
    if len(slides) != 142:
        raise SystemExit(f"Expected 142 slides, found {len(slides)}")
    ASSETS.mkdir(exist_ok=True)
    build_assets(slides)
    (ROOT / "index.html").write_text(render_index(slides), encoding="utf-8")
    print(f"Built simplified site with {len(EXAMPLE_SLIDES)} example slides at {ROOT}")


if __name__ == "__main__":
    main()
