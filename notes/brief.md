# Utsaha website — project brief

Source: call with Pooja Patil, 27 Oct 2026 (see `call-2026-10-27-transcript.txt`, auto-transcribed; Hindi/Kannada parts are garbled), plus corrections from Praneel.
Decision-maker on scope, pricing and timeline: **Prasanna sir**.

## What they want
A **static, simple website** for Utsaha, a new vertical under Sanmarga ("… Ventures Pvt Ltd"). It is the digital landing page that sends visitors to their apps, which are already built but not live yet.

Two verticals:
1. **Utsaha Lifestyle**
2. **Utsaha Good Food Lab**

**Open:** one site with a separate page per vertical, or two separate sites? Pooja will confirm after checking with Prasanna sir. Build it so either works.

## Current approach
- Build **now with placeholder** images, products and contact details, in the same style and structure as the existing Sanmargaha site.
- Swap in real content once the app, catalogue, images and other details arrive.

## Status (27 Oct 2026)
Placeholder build is done and tested: 6 pages + 404, SEO (meta, Open Graph, JSON-LD, sitemap, robots, icons, share image), desktop and mobile checks. See `README.md` for the launch checklist. Not yet in git or on GitHub.

## Content to tell
- **Lifestyle – stitching:** handmade, traditionally printed fabrics (Madhubani and similar; exact print names unclear in audio)
  - Women: everyday ethnic kurtis for college students, young professionals, women in general
  - Men: everyday traditional printed kurtas
  - Kids: frocks and kurtas for girls and boys, in the same materials
- **Marketplace for home makers:** arts and crafts, chutney pudi, papad, etc. from makers in tier-2/3 cities who have no market access. Utsaha buys their products and sells them.
- **Channels:** the app (online) plus 2–3 offline exhibitions a month in apartment complexes.
- **Cause link:** every purchase, from ₹99 to ₹3000, helps fund the **education of underprivileged children** who cannot afford it themselves, through Sankalp.
- **Women empowerment:** the women at their centre are single parents whom they trained and employed.
- **Positioning:** cause-driven but **not an NGO**. It aims for profit, and the profit helps a cause.
- **Tone:** emotional, high EQ, "very impressive".

## Design direction
**Match the existing sister sites.** Both are on GitHub (`Praneel7015`):

| | `Sanmargaha` (**primary template**) | `SankalpLearning` (reference) |
|---|---|---|
| Stack | Static HTML + one CSS file + vanilla JS, no build step | Ghost (Handlebars) theme |
| Fonts | **Samarkhan** (brand wordmark, `.samarkhan-word`), Cormorant Garamond (headings), Plus Jakarta Sans (body) | Outfit (display), DM Sans (body) |
| Palette | Navy `#232b4a` / plum `#5a3b69` on frost `#f4f3f6` | Teal `#0B8A8D` / amber `#F5A623` / coral `#E8554E` |
| Shared bits | `navigation.js` + `footer.js` mount the nav and footer; `main.js` handles sticky header, mobile menu, reveal animations, counters, back-to-top; FormSubmit contact form; WhatsApp button | Hero with stats row, icon partials, collage imagery |

Background styling also borrows from two more of Praneel's sites:
- **Vishwanathguruji** (Next.js, public): maroon `#7B1C2C` + gold on warm ivory, a tiled SVG motif across the whole page, and dark maroon bands with the same tile in a lighter tint
- **astro-site** (Next.js, private): code-drawn SVG ornaments (`Ornaments.tsx`: lotus-petal mandala, a hero wheel that turns slowly over 140s), arch-shaped image frames, a soft radial glow on dark bands, and respect for reduced-motion settings

### Decisions (confirmed by Praneel, 27 Oct)
- **Structure:** Sanmargaha's `template.md`: static HTML, one `styles.css`, shared `navigation.js` / `footer.js` / `main.js`, same button variants
- **Logo / wordmark:** "Sankalp" in the call meant **Sanmargaha**. Use the **Samarkhan** font wherever Sanmargaha uses it, mainly the logo wordmark (`.logo-text`) plus a few display words (`.samarkhan-word`). Headings use Cormorant Garamond, body text uses Plus Jakarta Sans.
- **Palette:** maroon + magenta on warm ivory, with a little gold kept only for mandala line-work
- **Mandalas everywhere:** a faint mandala tile across the whole page, a large slowly turning mandala behind the hero, corner mandalas on sections, dark maroon bands with a mandala tile, and mandala/lotus dividers
- **Feel:** clean and consistent throughout, and as simple as the client asked
- **Placeholders** for every image, product and contact detail until the client sends theirs. The APK, once received, becomes the reference for colours and screens.
- **Scope includes** SEO (meta tags, Open Graph, structured data, sitemap, robots, icons) and testing (desktop and mobile, links, console, accessibility basics)

Proposed pages (adapted from template.md):
- `index.html`: hero, cause stats, the two verticals, how a purchase helps, app CTA
- `lifestyle.html`: women / men / kids collections (placeholder products)
- `good-food-lab.html`: home-maker products and maker stories
- `our-cause.html`: education of underprivileged children + women empowerment (single-parent artisans)
- `exhibitions.html`: offline apartment exhibitions
- `contact.html`

If they choose two separate sites, `lifestyle` and `good-food-lab` each become the home page of their own site, sharing the same assets.

## Waiting on Pooja / Prasanna sir
- [ ] One site vs two
- [ ] Updated product list / catalogue (SKUs reduced) + sample images
- [ ] APK / app build (reference for colours and screens)
- [ ] Utsaha logo mark (wordmark is in Samarkhan for now)
- [ ] Contact email, phone, WhatsApp, address, exhibition schedule, app store links
- [ ] Domain name (needed for canonical URLs, sitemap, Open Graph)

## Timeline & money
- Promised: 1–2 days after her confirmation. She suggested **Saturday 31 Oct 2026**, pending Prasanna sir's approval.
- Pricing: discuss with Prasanna sir.
