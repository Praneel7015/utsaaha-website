/*
 * Past exhibitions / sales shown on /exhibitions/.
 *
 * To add a sale: put its photo in assets/img/exhibitions/ (a .jpg, about
 * 1200px wide; a .webp with the same name is used when present) and add one
 * entry to the top of PAST_SALES. The section stays hidden while the list is empty.
 *
 *   {
 *     venue: "Prestige Shantiniketan",        // apartment or venue name
 *     area: "Whitefield, Bengaluru",          // optional
 *     date: "2026-11-16",                     // YYYY-MM-DD
 *     photo: "2026-11-prestige-shantiniketan", // file name without extension
 *     alt: "Shoppers at the Utsaaha stall at Prestige Shantiniketan",
 *   },
 */
(() => {
  const PAST_SALES = [];

  const siteRoot = location.hostname === "praneel7015.github.io" ? "/utsaaha-website" : "";
  const formatDate = (iso) =>
    new Date(`${iso}T00:00:00`).toLocaleDateString("en-IN", { day: "numeric", month: "long", year: "numeric" });
  const esc = (text = "") =>
    String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  const render = () => {
    const section = document.querySelector("#past-sales");
    const grid = document.querySelector("#pastSales");
    if (!section || !grid || !PAST_SALES.length) return;

    grid.innerHTML = PAST_SALES.map((sale) => {
      const src = `${siteRoot}/assets/img/exhibitions/${esc(sale.photo)}`;
      return `
        <figure class="sale-card">
          <picture><source srcset="${src}.webp" type="image/webp" /><img src="${src}.jpg" alt="${esc(sale.alt || `Utsaaha exhibition at ${sale.venue}`)}" width="1200" height="900" loading="lazy" /></picture>
          <figcaption>
            <strong>${esc(sale.venue)}</strong>
            <span>${[sale.area, sale.date && formatDate(sale.date)].filter(Boolean).map(esc).join(" · ")}</span>
          </figcaption>
        </figure>`;
    }).join("");

    const count = section.querySelector("[data-sale-count]");
    if (count) count.textContent = String(PAST_SALES.length);
    section.hidden = false;
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();
