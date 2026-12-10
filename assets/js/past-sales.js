/*
 * Exhibitions on /exhibitions/: "Where we have been" and "Coming soon".
 *
 * Both lists come from ONE place, one row per exhibition, with the columns
 *
 *   status | venue | city | date | time | details | photo
 *
 *   status   Done or Upcoming (blank counts as Done)
 *   venue    apartment or venue name (needed for Done; Upcoming may leave it
 *            blank: "Venue to be announced")
 *   date     20/12/2026, 2026-12-20 or text such as "December 2026" / "TBA"
 *   time     optional, e.g. 10 am – 7 pm (shown for Upcoming)
 *   details  optional, e.g. Collections and artisan pieces (shown for Upcoming)
 *   photo    optional: a full https:// image link, or a file name in
 *            assets/img/exhibitions/ without .jpg (shown for Done)
 *
 * Done rows are shown in sheet order (put the newest at the top). Upcoming rows
 * are sorted by date. An Upcoming row whose full date has passed moves to
 * "Where we have been" by itself.
 *
 * Where the rows live:
 * 1. A Google Sheet (SHEET_CSV_URL below: File > Share > Publish to web > the
 *    Exhibitions tab > CSV). Edits show on the site within minutes.
 * 2. assets/data/exhibitions.json, the saved copy, used when no sheet is set
 *    or the sheet can't be reached. tools/build_partials.py also writes it into
 *    the HTML so search engines see the lists without running this script.
 */
(() => {
  // The client's "Utsaaha exhibitions" Google Sheet, Exhibitions tab (read-only CSV).
  // To switch to a "Publish to web" link, paste it here instead.
  const SHEET_CSV_URL =
    "https://docs.google.com/spreadsheets/d/11R5lO2ooYPQfqCpdLzLbrNikuyuRukJRRZbKb3yH6E0/gviz/tq?tqx=out:csv&headers=1&sheet=Exhibitions";

  const script = document.currentScript;
  const base = new URL("../", script ? script.src : location.href); // the assets/ folder
  const jsonUrl = new URL("data/exhibitions.json", base);
  const contactUrl = new URL("../contact/?topic=exhibition", base).href;
  const photoUrl = (name) => new URL(`img/exhibitions/${encodeURIComponent(name)}`, base).href;
  const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

  const esc = (text = "") =>
    String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

  // Keep the date rules in step with parse_date() in tools/build_partials.py.
  // Returns { y, m, d } (d may be 0 for month-only) or null.
  const parseDate = (value) => {
    const text = String(value || "").trim();
    let m = text.match(/^(\d{4})-(\d{1,2})(?:-(\d{1,2}))?$/);
    let y, mo, d;
    if (m) [, y, mo, d] = m;
    else if ((m = text.match(/^(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})$/))) [, d, mo, y] = m;
    else if ((m = text.match(/^([A-Za-z]{3,})\.?\s+(\d{4})$/))) {
      const i = MONTHS.findIndex((name) => m[1].slice(0, 3).toLowerCase() === name.toLowerCase());
      if (i < 0) return null;
      [y, mo] = [m[2], i + 1];
    }
    if (!y || mo < 1 || mo > 12) return null;
    return { y: +y, m: +mo, d: +(d || 0) };
  };
  const monthYear = (value) => {
    const p = parseDate(value);
    return p ? new Date(p.y, p.m - 1, 1).toLocaleDateString("en-IN", { month: "long", year: "numeric" }) : String(value || "").trim();
  };
  const isPast = (value) => {
    const p = parseDate(value);
    if (!p || !p.d) return false;
    const today = new Date();
    today.setHours(0, 0, 0, 0);
    return new Date(p.y, p.m - 1, p.d) < today;
  };
  const sortKey = (row) => {
    const p = parseDate(row.date);
    return p ? p.y * 10000 + p.m * 100 + (p.d || 32) : Infinity; // TBA last
  };
  const isUpcoming = (row) => /^(upcoming|coming|soon|planned|next)/i.test(String(row.status || "").trim());

  // Keep the markup in step with tools/build_partials.py.
  const pastCard = (sale) => {
    const meta = [sale.city, sale.date && monthYear(sale.date)].filter(Boolean).map(esc).join(" · ");
    let photo = "";
    if (sale.photo) {
      const link = /^https?:\/\//.test(sale.photo);
      const jpg = link ? sale.photo : `${photoUrl(sale.photo)}.jpg`;
      const webp = link ? "" : `<source srcset="${esc(photoUrl(sale.photo))}.webp" type="image/webp" />`;
      photo = `<picture>${webp}<img src="${esc(jpg)}" alt="Utsaaha exhibition at ${esc(sale.venue)}" width="1200" height="900" loading="lazy" /></picture>`;
    }
    return `<li class="venue${photo ? " has-photo" : ""}">${photo}<strong>${esc(sale.venue)}</strong>${meta ? `<span>${meta}</span>` : ""}</li>`;
  };

  const upcomingCard = (ev) => {
    const p = parseDate(ev.date);
    const badge = p && p.d ? [String(p.d), MONTHS[p.m - 1]] : ["TBA", p ? MONTHS[p.m - 1] : ""];
    const when = p ? "" : String(ev.date || "").trim(); // free text such as "Early January"
    const meta = [ev.city, when && !/^tba$/i.test(when) ? when : "", ev.time, ev.details].filter(Boolean).map(esc).join(" · ");
    return `<article class="event">
            <div class="event-date"><div><strong>${esc(badge[0])}</strong>${badge[1] ? `<span>${esc(badge[1])}</span>` : ""}</div></div>
            <div>
              <h3>${esc(ev.venue || "Venue to be announced")}</h3>
              <p>${meta || "Collections and artisan pieces"}</p>
            </div>
            <a class="btn btn-s btn-sm" href="${esc(contactUrl)}">Get details</a>
          </article>`;
  };

  const emptyUpcoming = `<article class="event event-empty">
            <div class="event-date"><div><strong>TBA</strong></div></div>
            <div>
              <h3>New dates coming soon</h3>
              <p>Message us on WhatsApp to hear about the next exhibition first.</p>
            </div>
            <a class="btn btn-s btn-sm" href="${esc(contactUrl)}">Get details</a>
          </article>`;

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
    return body.map((cells) => Object.fromEntries(keys.map((k, i) => [k, (cells[i] || "").trim()])));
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
    return (await res.json()).exhibitions;
  };

  const split = (rows) => {
    const past = [], upcoming = [], passed = [];
    for (const row of rows) {
      if (!row || !Object.values(row).some((v) => String(v || "").trim())) continue;
      if (isUpcoming(row)) (isPast(row.date) ? passed : upcoming).push(row);
      else if (row.venue) past.push(row);
    }
    passed.sort((a, b) => sortKey(b) - sortKey(a)); // just happened: newest first, above the rest
    upcoming.sort((a, b) => sortKey(a) - sortKey(b));
    return { past: [...passed.filter((r) => r.venue), ...past], upcoming };
  };

  const render = async () => {
    const pastSection = document.querySelector("#past-sales");
    const pastList = document.querySelector("#pastSales");
    const upcomingList = document.querySelector("#upcomingEvents");
    if (!pastList && !upcomingList) return;
    let lists;
    try {
      lists = split(await load());
    } catch {
      return; // keep the copy already in the HTML
    }
    if (pastList) {
      pastList.innerHTML = lists.past.map(pastCard).join("");
      document.querySelectorAll("[data-sale-count]").forEach((el) => (el.textContent = String(lists.past.length)));
      if (pastSection) pastSection.hidden = !lists.past.length;
    }
    if (upcomingList) upcomingList.innerHTML = lists.upcoming.length ? lists.upcoming.map(upcomingCard).join("") : emptyUpcoming;
  };

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", render);
  else render();
})();
