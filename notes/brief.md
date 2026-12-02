# Utsaaha websites — project brief

Sources:
- Call with Pooja Patil, 27 Oct 2026 (`call-2026-10-27-transcript.txt`, auto-transcribed; Hindi/Kannada parts garbled)
- Client WhatsApp message + voice note, 28 Oct 2026 (`client-message-2026-10-28.md`, `voice-note-2026-10-28-transcript.txt`; voice note is clear English)
- Corrections from Praneel

Decision-maker on scope, pricing and timeline: **Prasanna sir**.

## What they want (updated 28 Oct)
**Two separate static websites**, one per app:
1. **Utsaaha Lifestyle**: **priority, build first**
2. **Utsaaha – The Good Food Lab**: after Lifestyle

Each is a landing page for its own app. The Utsaaha Lifestyle Android app is now available; its Play Store link is wired into the Lifestyle site. The client supplied a new apparel photo batch on 2 Dec 2026.

## Decisions (Praneel, 28 Oct)
1. **Spelling: "Utsaaha"** (double a), as in the client's message. Used everywhere: wordmark, titles, copy, share image.
2. **"Two children":** every purchase helps **two children** with their foundational education (not "a child", not "poor children").
3. **Parent company: Sankalp.** Sankalp, Sanmargaha and Utsaaha sit under the same umbrella; the site says Utsaaha is **part of Sankalp**, a social enterprise in education.
4. **Exhibitions:** 2–4 per month.
5. **Home-based artisans** (jewellery, crafts, decor) belong to **Lifestyle**. Good Food Lab scope waits for its write-up.
6. **Developer credit:** footer bottom row says **"Made by Praneel S"**, linking to https://praneel.sindhole.com/contact, the same as on Praneel's other sites (sindhole-polymers, gslawfirm, shrikaa, lux-car-care). Also added to `website-starter`.

## Utsaaha Lifestyle: content (from the 28 Oct voice note)
**What it is:** a platform for women empowerment, with two parts.

**1. In-house production unit**
- Traditional everyday / daily-wear outfits:
  - Women: kurtis
  - Men: kurtas
  - Boys: kurtas
  - Girls: frocks and lehengas
  - **Petwear:** jackets for cats and dogs
- **Sustainable, breathable cotton**, with traditional Indian prints: **Ajrak, Kalamkari, Bandhani, Indigo**
- Traditional weaves: **Ilkal, Paithani**, etc.
- **Seasonal collections:** each season's designs use one particular print or weave (not all at once)

**2. Home-based artisans**
- Talented women at home who make **jewellery, arts and crafts, handmade items and decor**
- They have no access to the public and haven't sold outside before; Utsaaha Lifestyle is their platform

**How it sells**
- Online app (in progress)
- Offline exhibitions, **2–4 per month**, at different venues and apartments

**The cause, at three levels**
1. **Fabric (root):** sustainable cotton creates demand that supports producers; traditional Indian prints keep the heritage alive
2. **The unit:** hand-picked women (single mothers, women in need, women who run their families). Each one is case-studied, then trained and employed
3. **The customer:** every purchase contributes to the foundational education of two children through **Sankalp**, the parent company, a social enterprise in education (decided: "two children")

**Positioning / tone** (27 Oct call, still valid): cause-driven but **not an NGO**; emotional, high EQ, "very impressive".

## Utsaaha – The Good Food Lab: content (27 Oct call; write-up pending)
- Home makers in tier-2/3 towns making chutney pudi, papad, etc. who have no market access; Utsaaha buys and sells their products
- Same channels (app + exhibitions) and the same cause link
- Write-up still not received on 31 Oct; built with placeholders (see the Good Food Lab repo's brief)

## Plan for two sites
- **Lifestyle site** = this repo, restructured: home, Collections (in-house range + prints/weaves + seasonal), Artisans (home-based women), Our Cause (three levels), Exhibitions, Contact. Good Food Lab content comes out; at most a footer link to the sister site.
- **Good Food Lab site** = new repo from `../website-starter`, same house style. A slightly different accent could tell the two apart (open: confirm with Praneel).
- Both share the maroon/magenta/mandala look so they read as one family.

## Status (28 Oct 2026)
- Single-site placeholder build is done and tested, and on GitHub (`Praneel7015/utsaha-website`, private)
- **Lifestyle site restructured (28 Oct):** Home, Collections, Artisans, Our Cause, Exhibitions, Contact, 404, using the voice-note content and all decisions above. Good Food Lab content removed. SEO updated (Sankalp as `parentOrganization`), placeholder art regenerated, "Made by Praneel S" credit added. Checks and desktop/phone tests pass.
- Product categories, fabric details, product names, sizes and the current season remain to be confirmed against the in-app catalogue; imagery now uses the client-supplied 1 Dec 2026 batch
- **Good Food Lab built (31 Oct)** as a placeholder site in `../utsaaha-good-food-lab` (its own repo), from this site's structure with a chilli/turmeric accent; both footers link to each other. Its specifics are in `../utsaaha-good-food-lab/notes/brief.md`.
- Next: swap in the client's images and write-ups when they arrive (promised 29 Oct, not received by 31 Oct)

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

Original single-site page list (27 Oct; **superseded** by "Plan for two sites" above, kept for reference):
- `index.html`: hero, cause stats, the two verticals, how a purchase helps, app CTA
- `lifestyle.html`: women / men / kids collections (placeholder products)
- `good-food-lab.html`: home-maker products and maker stories
- `our-cause.html`: education of underprivileged children + women empowerment (single-parent artisans)
- `exhibitions.html`: offline apartment exhibitions
- `contact.html`


## Waiting on Pooja / Prasanna sir
- [x] One site vs two → **two sites** (28 Oct)
- [x] Spelling, "two children", parent company → decided by Praneel (see Decisions)
- [ ] Images + write-up of the venture (promised 29 Oct)
- [ ] Updated product list / catalogue + this season's print/weave
- [ ] APK / app build (reference for colours and screens), one per app
- [ ] Utsaaha logo mark(s)
- [ ] Contact email, phone, WhatsApp, address, exhibition schedule, app store links
- [ ] Domain name(s), one per site

## Timeline & money
- Client asked us to propose a timeline. Earlier suggestion was **Saturday 31 Oct 2026** for one site.
- Proposed reply: see the end of this brief.
- Pricing: discuss with Prasanna sir (now for **two** sites).

## Draft reply to the client (for Praneel to edit and send)
> Namaste ma'am, thank you for the details and the voice note. Noted on two separate websites, with Utsaaha Lifestyle first.
> Once I receive the images and write-up, I can share the Utsaaha Lifestyle website within **2 working days**, and Utsaaha – The Good Food Lab within **2 working days after that**.
> I'll also need the contact details (phone, email, WhatsApp, address), the domain name for each site, and the app links once they're live.
