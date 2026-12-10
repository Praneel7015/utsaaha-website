/*
 * Exhibitions conducted so far, on /exhibitions/.
 *
 * The list lives in ONE place. Pick one:
 *
 * 1. assets/data/exhibitions.json (default). Edit it on GitHub (pencil icon),
 *    add a line at the top of "past", commit. The site shows it once the
 *    hosting has pulled the change.
 *
 * 2. A Google Sheet, for instant updates with no upload at all. Make a sheet
 *    with the columns  venue | city | date | photo  (date as YYYY-MM-DD,
 *    photo optional), then File > Share > Publish to web > CSV, and paste
 *    that link below. Every visitor then gets the sheet's current rows; the
 *    JSON file is used only if the sheet cannot be reached.
 *
 * A photo is a file name in assets/img/exhibitions/ without the extension
 * (a .jpg about 1200px wide; a .webp with the same name is used if present).
 * The HTML also carries a copy of the list, written by tools/build_partials.py,
 * so search engines see it and it shows even before this script runs.
 */
(() => {
  const SHEET_CSV_URL = "";

  const script = document.currentScript;
  const base = new URL("../", script ? script.src : location.href); // the assets/ folder
  const jsonUrl = new URL("data/exhibitions.json", base);
  const photoUrl = (name) => new URL(`img/exhibitions/${encodeURIComponent(name)}`, base).href;

  const esc = (text = "") =>
    String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const formatDate = (iso) => {
    const d = new Date(`${iso}T00:00:00`);
    return Number.isNaN(d.getTime()) ? "" : d.toLocaleDateString("en-IN", { month: "long", year: "numeric" });
  };

  // Keep in step with render_past_exhibitions() in tools/build_partials.py.
  const card = (sale) => {
    const meta = [sale.city, sale.date && formatDate(sale.date)].filter(Boolean).map(esc).join(" · ");
    const photo = sale.photo
      ? `<picture><source srcset="${photoUrl(sale.photo)}.webp" type="image/webp" /><img src="${photoUrl(sale.photo)}.jpg" alt="Utsaaha exhibition at ${esc(sale.venue)}" width="1200" height="900" loading="lazy" /></picture>`
      : "";
    return `<li class="venue${photo ? " has-photo" : ""}">${photo}<strong>${esc(sale.venue)}</strong>${meta ? `<span>${meta}</span>` : ""}</li>`;
  };

  const parseCsv = (text) => {
    const rows = [];
    let row = [], field = "", quoted = false;
    for (let i = 0; i < text.length; i++) {
      const c = text[i];
      if (quoted) {
        if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
        else if (c === '"') quoted = false;
        else field += c;
      } else if (c === '"') quoted = true;
      else if (c === ",") { row.push(field); field = ""; }
      else if (c === "\n" || c === "\r") {
        if (c === "\r" && text[i + 1] === "\n") i++;
        row.push(field); rows.push(row); row = []; field = "";
      } else field += c;
    }
    if (field || row.length) { row.push(field); rows.push(row); }
    const [head = [], ...body] = rows;
    const keys = head.map((h) => h.trim().toLowerCase());
    return body
      .map((cells) => Object.fromEntries(keys.map((k, i) => [k, (cells[i] || "").trim()])))
      .filter((r) => r.venue);
  };

  const load = async () => {
    if (SHEET_CSV_URL) {
      try {
        const res = await fetch(SHEET_CSV_URL, { cache: "no-store" });
        if (res.ok) return parseCsv(await res.text());
      } catch { /* fall back to the JSON file */ }
    }
    const res = await fetch(jsonUrl, { cache: "no-cache" });
    if (!res.ok) throw new Error(`exhibitions.json: ${res.status}`);
    return (await res.json()).past.filter((r) => r && r.venue);
  };

  const render = async () => {
    const section = document.querySelector("#past-sales");
    const list = document.querySelector("#pastSales");
    if (!section || !list) return;
    let sales;
    try {
      sales = await load();
    } catch {
      return; // keep the copy already in the HTML
    }
    list.innerHTML = sales.map(card).join("");
    section.querySelectorAll("[data-sale-count]").forEach((el) => (el.textContent = String(sales.length)));
    section.hidden = !sales.length;
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();
