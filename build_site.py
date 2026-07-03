#!/usr/bin/env python3
from __future__ import annotations

import html
import json
import re
import shutil
from pathlib import Path

from pptx import Presentation


ROOT = Path(__file__).resolve().parent
DECK = Path("/Users/apeters/Documents/acl26_tutorial_deck/claude-gen")
PPTX = DECK / "ACL2026_Tutorial_Data_Frontier_for_LLMs.pptx"
ASSETS = ROOT / "assets"
EXAMPLES = ASSETS / "examples"
EXAMPLE_SOURCES = ASSETS / "example_sources"
AUTHOR_IMAGES = ASSETS / "authors"

PPTX_URL = "https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial/releases/download/v1.0/ACL2026_Tutorial_Data_Frontier_for_LLMs.pptx"
VIDEO_URL = "https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial/releases/download/v1.0/acl26_data_tutorial_record_trimmed.mp4"
REPO_URL = "https://github.com/ACL26DataTutorial/acl-data-frontier-tutorial"
PAGES_URL = "https://acl26datatutorial.github.io/acl-data-frontier-tutorial/"

AUTHORS = [
    {
        "name": "Lijun Wu",
        "role": "Young Scientist; data-centric intelligence, post-training, and evaluation",
        "affiliation": "Shanghai AI Laboratory",
        "link": "https://apeterswu.github.io/",
        "photo": "assets/authors/lijun.png",
        "initials": "LW",
    },
    {
        "name": "Wentao Zhang",
        "role": "Assistant Professor; data-centric AI systems and executable workflows",
        "affiliation": "Peking University",
        "link": "https://zwt233.github.io/",
        "photo": "assets/authors/wentao.png",
        "initials": "WZ",
    },
    {
        "name": "Conghui He",
        "role": "Young Leading Scientist; open data, document intelligence, and infrastructure",
        "affiliation": "Shanghai AI Laboratory",
        "link": "https://conghui.github.io/",
        "photo": "assets/authors/conghui.png",
        "initials": "CH",
    },
]

SCHEDULE = [
    ("09:00-09:15", "Opening: why LLM progress is increasingly data-centric"),
    ("09:15-10:30", "Part 1-2: data lifecycle, selection, curation, and multimodal data filtering"),
    ("10:30-11:00", "Break"),
    ("11:00-12:10", "Part 3: data synthesis for instruction following, reasoning, multimodal tasks, and agents"),
    ("12:10-12:25", "Part 4: open-source tools and platforms for reproducible data work"),
    ("12:25-12:30", "Conclusion: data recipes, evidence, and Q&A"),
]

OUTLINE_SECTIONS = [
    ("Data-centric view", "How pretraining, post-training, evaluation, and deployment form a feedback loop around data."),
    ("Selection and curation", "How quality, deduplication, diversity, safety, data value, and target relevance are measured as interventions."),
    ("Data synthesis", "How synthetic instruction, reasoning, preference, multimodal, GUI, web, and agent data fill high-value gaps."),
    ("Tools and platforms", "How DataFlow, MinerU, OpenDataLab, and OpenDataArena make data recipes executable, inspectable, and reusable."),
    ("Tutorial takeaways", "How to diagnose a data problem, choose the right data operation, and look for evidence that model behavior changed."),
]

REFERENCES = [
    ("Bai et al., 2022", "Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback.", "https://arxiv.org/abs/2204.05862"),
    ("Bayer et al., 2024", "ActiveLLM: Large Language Model-Based Active Learning for Textual Few-Shot Scenarios.", "https://arxiv.org/abs/2405.10808"),
    ("Chen et al., 2023", "AlpaGasus: Training a Better Alpaca with Fewer Data.", "https://arxiv.org/abs/2307.08701"),
    ("Gao et al., 2020", "The Pile: An 800GB Dataset of Diverse Text for Language Modeling.", "https://arxiv.org/abs/2101.00027"),
    ("Gao et al., 2025", "A Strategic Coordination Framework of Small LLMs Matches Large LLMs in Data Synthesis.", "https://arxiv.org/abs/2504.12322"),
    ("Hubotter et al., 2024", "Efficiently Learning at Test-Time: Active Fine-Tuning of LLMs.", "https://arxiv.org/abs/2410.08020"),
    ("Lee et al., 2021", "Deduplicating Training Data Makes Language Models Better.", "https://arxiv.org/abs/2107.06499"),
    ("Li et al., 2022", "Competition-Level Code Generation with AlphaCode.", "https://www.science.org/doi/10.1126/science.abq1158"),
    ("Liu et al., 2023", "What Makes Good Data for Alignment? A Comprehensive Study of Automatic Data Selection in Instruction Tuning.", "https://arxiv.org/abs/2312.15685"),
    ("Mitra et al., 2024", "AgentInstruct: Toward Generative Teaching with Agentic Flows.", "https://arxiv.org/abs/2407.03502"),
    ("Mukherjee et al., 2023", "Orca: Progressive Learning from Complex Explanation Traces of GPT-4.", "https://arxiv.org/abs/2306.02707"),
    ("Radford et al., 2021", "Learning Transferable Visual Models From Natural Language Supervision.", "https://arxiv.org/abs/2103.00020"),
    ("Raffel et al., 2020", "Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer.", "https://jmlr.org/papers/v21/20-074.html"),
    ("Schuhmann et al., 2022", "LAION-5B: An Open Large-Scale Dataset for Training Next Generation Image-Text Models.", "https://arxiv.org/abs/2210.08402"),
    ("Singh et al., 2024", "Aya Dataset: An Open-Access Collection for Multilingual Instruction Tuning.", "https://arxiv.org/abs/2402.06619"),
    ("Touvron et al., 2023", "Llama 2: Open Foundation and Fine-Tuned Chat Models.", "https://arxiv.org/abs/2307.09288"),
    ("Wang et al., 2022", "Self-Instruct: Aligning Language Models with Self-Generated Instructions.", "https://arxiv.org/abs/2212.10560"),
    ("Wei et al., 2022", "Chain-of-Thought Prompting Elicits Reasoning in Large Language Models.", "https://arxiv.org/abs/2201.11903"),
    ("Wenzek et al., 2019", "CCNet: Extracting High Quality Monolingual Datasets from Web Crawl Data.", "https://arxiv.org/abs/1911.00359"),
    ("Xu et al., 2023", "WizardLM: Empowering Large Language Models to Follow Complex Instructions.", "https://arxiv.org/abs/2304.12244"),
    ("Zheng et al., 2023", "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena.", "https://arxiv.org/abs/2306.05685"),
    ("Zhou et al., 2023", "LIMA: Less Is More for Alignment.", "https://arxiv.org/abs/2305.11206"),
]

EXAMPLE_SLIDES = [
    11,
    24,
    38,
    45,
    69,
    70,
    84,
    103,
]

BIBTEX = """@inproceedings{wu2026datafrontier,
  title     = {The Data Frontier for Large Language Models: Selection, Synthesis, and Tools},
  author    = {Wu, Lijun and Zhang, Wentao and He, Conghui},
  booktitle = {Tutorial at the Annual Meeting of the Association for Computational Linguistics},
  year      = {2026},
  month     = {July},
  note      = {ACL 2026 Tutorial, July 2, 2026, 9:00 AM--12:30 PM},
  url       = {https://acl26datatutorial.github.io/acl-data-frontier-tutorial/}
}"""


def parse_deck() -> dict[int, dict]:
    prs = Presentation(PPTX)
    slides = {}
    for n, slide in enumerate(prs.slides, start=1):
        text_blocks = []
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                text = "\n".join(line.strip() for line in shape.text.splitlines() if line.strip())
                if text:
                    text_blocks.append(text)

        title = text_blocks[0] if text_blocks else f"Slide {n}"
        if title.strip().isdigit() and len(text_blocks) > 1:
            title = text_blocks[1]
        title = " ".join(title.split())

        points = []
        for block in text_blocks[1:]:
            for line in block.splitlines():
                line = re.sub(r"^[•\\-\\d\\.\\)\\s]+", "", line).strip()
                if len(line) >= 18 and line.lower() != title.lower():
                    points.append(line)
                if len(points) == 3:
                    break
            if len(points) == 3:
                break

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


def make_author_image(sources: list[Path], dst: Path) -> None:
    try:
        from PIL import Image, ImageDraw
    except Exception as exc:  # pragma: no cover
        raise SystemExit("Pillow is required: python3 -m pip install Pillow") from exc

    src = next((path for path in sources if path.exists() and path != dst), None)
    if src is None:
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(src) as im:
        im = im.convert("RGBA")
        side = min(im.size)
        left = (im.width - side) // 2
        top = (im.height - side) // 2
        im = im.crop((left, top, left + side, top + side))
        im = im.resize((320, 320))

        mask = Image.new("L", im.size, 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0, im.width - 1, im.height - 1), fill=255)

        rounded = Image.new("RGBA", im.size, (255, 255, 255, 0))
        rounded.paste(im, (0, 0), mask)
        rounded.save(dst, "PNG", optimize=True)


def build_assets(slides: dict[int, dict]) -> None:
    if EXAMPLES.exists():
        shutil.rmtree(EXAMPLES)
    EXAMPLES.mkdir(parents=True, exist_ok=True)

    for n in EXAMPLE_SLIDES:
        src = EXAMPLE_SOURCES / f"slide_{n:03d}.png"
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

    make_author_image([AUTHOR_IMAGES / "lijun_source.png", AUTHOR_IMAGES / "lijun.webp"], AUTHOR_IMAGES / "lijun.png")
    make_author_image([AUTHOR_IMAGES / "wentao_source.jpg", AUTHOR_IMAGES / "wentao.webp"], AUTHOR_IMAGES / "wentao.png")
    make_author_image([AUTHOR_IMAGES / "conghui_source.jpg", AUTHOR_IMAGES / "conghui.webp"], AUTHOR_IMAGES / "conghui.png")


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def render_author_cards() -> str:
    return "\n".join(
        f"""
        <article class="author-card">
          <a class="avatar" href="{esc(author['link'])}" target="_blank" rel="noreferrer">
            <img src="{esc(author['photo'])}" alt="{esc(author['name'])} portrait" loading="lazy">
          </a>
          <h3><a href="{esc(author['link'])}" target="_blank" rel="noreferrer">{esc(author['name'])}</a></h3>
          <p class="affiliation">{esc(author['affiliation'])}</p>
          <p>{esc(author['role'])}</p>
        </article>
        """
        for author in AUTHORS
    )


def render_schedule() -> str:
    return "\n".join(
        f"""
        <div class="schedule-row{' break-row' if topic == 'Break' else ''}">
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


def render_references() -> str:
    return "\n".join(
        f"""
        <li>
          <a href="{esc(url)}" target="_blank" rel="noreferrer"><strong>{esc(label)}</strong></a>
          <span>{esc(title)}</span>
        </li>
        """
        for label, title, url in REFERENCES
    )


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
        <p class="event-time">July 2, 2026, 9:00 AM-12:30 PM</p>

        <div class="authors">
          {render_author_cards()}
        </div>

        <div class="buttons">
          <a class="button primary" href="{PPTX_URL}">Download Slides</a>
          <a class="button" href="#recording">Watch Recording</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container narrow">
        <h2>Abstract</h2>
        <p>
          As the development of Large Language Models (LLMs) matures, the focus of the research community is undergoing a critical shift from a purely model-centric to a data-centric paradigm. It is now evident that the quality, diversity, and composition of training data—not merely its scale—are the primary drivers of a model's advanced capabilities, from complex reasoning to reliable instruction following. However, acquiring and curating such high-quality data remains a significant bottleneck.
        </p>
        <p>
          This tutorial provides a comprehensive and practical guide to the state-of-the-art in data research directions for LLMs. We structure the tutorial around the two core pillars of modern data strategy: intelligent data selection and advanced data synthesis.
        </p>
        <p>
          In the first part, we delve into methods for curating the most valuable information from vast, noisy datasets, covering techniques like LLM-as-a-judge for automated quality filtering and active learning for maximizing annotation efficiency. The second part explores the synthetic data revolution, detailing paradigms that range from generating complex reasoning traces, such as Chain-of-Thought, to deploying sophisticated multi-agent workflows that can autonomously create high-quality, diverse instruction data from raw seeds.
        </p>
        <p>
          Finally, we will conclude with a practical overview of open-source tools and platforms that facilitate these data-centric workflows, empowering researchers and practitioners to build better models through better data. Attendees will leave with a principled framework and actionable insights for designing and implementing the advanced data strategies required to build the next generation of powerful, specialized, and aligned LLMs.
        </p>
      </div>
    </section>

    <section class="section alt" id="recording">
      <div class="container narrow">
        <h2>Tutorial Recording</h2>
        <p class="section-intro">The full tutorial recording is available for browser preview. The video is hosted as a GitHub Release asset, so initial loading may take a few seconds.</p>
        <div class="video-frame">
          <video controls preload="metadata">
            <source src="{VIDEO_URL}" type="video/mp4">
          </video>
        </div>
        <div class="buttons compact">
          <a class="button" href="{VIDEO_URL}">Open Video</a>
        </div>
      </div>
    </section>

    <section class="section alt">
      <div class="container narrow">
        <h2>Schedule</h2>
        <p class="section-intro">July 2, 2026, 9:00 AM-12:30 PM, with a 30-minute break from 10:30 AM to 11:00 AM.</p>
        <div class="schedule">
          {render_schedule()}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container narrow">
        <h2>Outline</h2>
        <ol class="outline">
          {render_outline()}
        </ol>
      </div>
    </section>

    <section class="section alt">
      <div class="container">
        <h2>Representative Examples</h2>
        <p class="section-intro">A few pages from the current deck illustrate the main arc: lifecycle framing, selection, multimodal data, our synthesis work, dataset-value benchmarking, and open-source tools.</p>
        <div class="examples">
          {render_examples(slides)}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <h2>References</h2>
        <ol class="references">
          {render_references()}
        </ol>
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
    slides = parse_deck()
    if len(slides) != 122:
        raise SystemExit(f"Expected 122 slides, found {len(slides)}")
    ASSETS.mkdir(exist_ok=True)
    build_assets(slides)
    (ROOT / "index.html").write_text(render_index(slides), encoding="utf-8")
    print(f"Built simplified site with {len(EXAMPLE_SLIDES)} example slides at {ROOT}")


if __name__ == "__main__":
    main()
