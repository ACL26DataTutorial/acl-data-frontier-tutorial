const gallery = document.querySelector("#slide-gallery");
const search = document.querySelector("#slide-search");
const dialog = document.querySelector("#slide-dialog");
const dialogImage = document.querySelector("#dialog-image");
const dialogSection = document.querySelector("#dialog-section");
const dialogTitle = document.querySelector("#dialog-title");
const dialogPoints = document.querySelector("#dialog-points");
const dialogScript = document.querySelector("#dialog-script");
const dialogClose = document.querySelector("#dialog-close");

function pad(n) {
  return String(n).padStart(3, "0");
}

function slideMatches(slide, query) {
  if (!query) return true;
  const haystack = [
    slide.n,
    slide.title,
    slide.section,
    ...slide.points,
    slide.script,
  ]
    .join(" ")
    .toLowerCase();
  return haystack.includes(query.toLowerCase());
}

function renderGallery(query = "") {
  const slides = window.SLIDES.filter((slide) => slideMatches(slide, query));
  gallery.innerHTML = "";
  for (const slide of slides) {
    const button = document.createElement("button");
    button.type = "button";
    button.id = `slide-${slide.n}`;
    button.innerHTML = `
      <img src="${slide.image}" alt="Slide ${slide.n}: ${escapeHtml(slide.title)}" loading="lazy">
      <div class="gallery-copy">
        <div class="gallery-meta">Slide ${pad(slide.n)} · ${escapeHtml(slide.section)}</div>
        <h3>${escapeHtml(slide.title)}</h3>
      </div>
    `;
    button.addEventListener("click", () => openSlide(slide));
    gallery.appendChild(button);
  }
}

function openSlide(slide) {
  dialogImage.src = slide.image;
  dialogImage.alt = `Slide ${slide.n}: ${slide.title}`;
  dialogSection.textContent = `Slide ${pad(slide.n)} · ${slide.section}`;
  dialogTitle.textContent = slide.title;
  dialogPoints.innerHTML = slide.points.length
    ? `<ul>${slide.points.map((point) => `<li>${escapeHtml(point)}</li>`).join("")}</ul>`
    : "";
  dialogScript.textContent = slide.script || "No script available.";
  if (typeof dialog.showModal === "function") {
    dialog.showModal();
  }
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

search.addEventListener("input", () => renderGallery(search.value.trim()));
dialogClose.addEventListener("click", () => dialog.close());
dialog.addEventListener("click", (event) => {
  if (event.target === dialog) dialog.close();
});

renderGallery();
