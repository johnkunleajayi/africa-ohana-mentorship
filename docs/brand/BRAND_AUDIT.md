# Africa Ohana brand audit

Inspected 12 November 2026. Sole branding authority: https://www.africaohana.com/ . This is an evidence-led website audit, not an official brand manual. **Verified** means observed in that page's DOM, inline CSS, computed styles or asset inventory. Assigning primary/secondary brand roles is **proposed** until the organisation confirms them.

## Identity and positioning

Verified public name: Africa Ohana (page title/header also uses AFRICA OHANA). The legal entity name is unverified. Homepage content positions the organisation around Salesforce and AI learning, career opportunities, mentors and African/diaspora community connections. Its footer uses a continental career-success tagline. Audience: learners and Salesforce professionals across Africa and the diaspora; this is a synthesis of homepage content, not a formal audience specification. Welcoming, career-focused and community-centred personality is an interpretation of that content and community imagery.

## Evidence register

All selectors below refer to https://www.africaohana.com/ . `SOURCE_EVIDENCE.json` retains the inspected inline style blocks, stylesheet URLs and image metadata. Cross-origin external stylesheets were identified but not fully downloaded; computed styles supplement inline evidence.

| Evidence | Verified observation |
|---|---|
| E1: header `img[alt="AFRICA OHANA"]` | Official header logo source below; natural dimensions 330 × 346 in this browser response. Same source appears in two header variants. |
| E2: `.programs-section`, `.programs-header`, `.program-card`, `.program-icon` | Teal, navy, ochre, gold, brown and cyan; 8px cards, 18px padding, 18px grid gap, subtle shadow. |
| E3: `.ao-twp`, `.aoj` | Navy-to-teal banners; gold eyebrow; white text; pill CTAs; 16–18px panel radii. |
| E4: `.aoe`, `.aoe-card`, `.aoe-pill`, `.aoe-btn` | White panels, 10px card radius, category-coloured left edge, textual live/soon/completed badges. |
| E5: `@font-face` and computed `h2`, `p`, header links | Amiri, Open Sans and Poppins declarations; computed examples below. |
| E6: `.aog`, `.aof` | Georgia/Times serif overrides, community photographs/testimonials, three-column footer becoming one column. |
| E7: inline `@media` rules | Thresholds at 560, 640, 767/768, 900 and 1024px; distinct grid and stacking rules, rather than one universal breakpoint. |

## Logo

Source: https://images.squarespace-cdn.com/content/v1/6876382ef75a4a61bab5f0f9/1ebd5a95-5b08-4b9c-b000-3d385685cf54/AfricaOhana.jpg?format=1500w

Saved as `frontend/public/brand/africa-ohana-official-header.webp`. The CDN returned `image/webp` despite the JPG URL; bytes were copied without conversion, redrawing or cropping. The emblem contains a connected-node enclosure around the Africa Ohana wordmark, with warm gold/brown, teal and dark details. No vector master, transparent master, monochrome or dark/light variation was verified. The two header images are not evidence of two distinct logos. Do not recolour or distort this asset. Its white-backed appearance warrants a neutral logo plate in a proposed dark theme.

`ASSET_MANIFEST.json` records source/content type; local byte hash and decoded dimensions are recorded in README validation. Public accessibility establishes provenance, not a redistribution licence: explicit reuse terms were not found in the inspected homepage. Retain internally as the requested reference asset; confirm brand-owner usage rights before publishing. Partner badges and third-party logos are not Africa Ohana logo alternatives. No unrelated site was used as branding authority; a partner-badge URL embedded by the official homepage was observed only, not used to infer brand identity.

## Verified website palette

| HEX | Observed use / evidence |
|---|---|
| `#399BA4` | Programme icon/status, impact-section background, banner gradient endpoint (E2/E3) |
| `#399AA2` | Computed header/navigation text (E5); keep distinct from #399BA4 |
| `#14367C` | Programme/event headings, banner start, CTA text (E2–E4) |
| `#BF741B` | Icon gradient, Dreamin' category CTA (E2/E4) |
| `#D2B57C` | Eyebrows, community CTA, footer headings (E3/E6) |
| `#6F4A24` | Programme descriptions and dates (E2/E4) |
| `#019CDC` | Programme and impact icon gradient (E2) |
| `#2E7D4F` / `#A8327A` | Partnership / community event CTA backgrounds (computed E4) |
| `#FFFFFF` / `#FAFAFA` | White cards / completed event surface (E4) |
| `#2E282B` / `#555555` / `#666666` / `#777777` / `#E9E9E9` | Event text, completed titles, notes, dates and completed pill (E4) |
| `#F4F3E8` / `#212E21` | Computed skip-link text / donate-link background in initial inspection (E5); not a claim that these are dominant brand colours |

There is no verified organisation-wide primary/secondary/accent naming scheme, print palette, Pantone specification or official dark palette. Recommendation: teal as identity colour, navy as readable primary action colour, gold as restrained accent. These roles are application proposals.

## Typography

Verified declared families: Amiri (normal/italic bold declarations), Open Sans (including 300 and 700), Poppins (normal/italic declarations). Computed homepage samples: section H2 Amiri 700, 24px/31.1808px at narrow inspection; partner H2 Amiri 700, 23.2px/29px; paragraph Open Sans 300, 15.2px/22.8px; base Open Sans 300, 16px/28.8px; partner CTA Open Sans 700, 14.4px/28.8px; initial donate link Poppins 500, 19.2px. Computed font values can include synthesis: they do not prove a corresponding font file loaded for every weight. `.aog h2` explicitly uses Georgia/Times New Roman italic 700, 2em; `.aof__brand` uses Georgia/Times bold 1.5em. This is a mixed typography system, not a verified single-font standard.

Font licences for upstream open families: [Amiri](https://github.com/google/fonts/blob/main/ofl/amiri/OFL.txt), [Open Sans](https://github.com/google/fonts/blob/main/ofl/opensans/OFL.txt), [Poppins](https://github.com/google/fonts/blob/main/ofl/poppins/OFL.txt). No font binaries were downloaded. Do not redistribute Georgia files; use the system fallback or upstream licensed Amiri for future heading use. Final font packaging and licences must be checked when implementation starts.

## Layout, components and responsive observations

Desktop override 1440×1000: horizontal navigation (Home, About, Our Team, Our Partners, Blog, Careers, Join, Donate), emblem left, prominent partner banner preceding events; no separate conventional marketing hero was observed. Programme grid computed as three columns; events two columns. Large white surfaces, rounded panels, colour-coded borders and pill buttons recur. Website CSS contains gradients and hover translations; adoption is optional, not a reason to add arbitrary application gradients.

Tablet override 768×1024: collapsed Open Menu control observed. CSS puts programme/events/stat grids in one column at max-width 768px, while the outer Squarespace desktop grid begins at min-width 768px. This overlap deserves care; do not copy the site's breakpoint mechanics blindly.

Mobile override 390×844: menu opens to full navigation, programme/event/footer computed grids each have one column, page document scrollWidth 375px (browser scrollbar occupies part of the 390px viewport). Main banner stacks, centred text and badge, smaller logo and pill CTA. CSS uses 6vw mobile gutters; desktop grid fallback max width 1500px and 4vw gutters are declarations, not an official application layout rule. Gallery CSS changes testimonials 3→2→1 columns and photographs 4→2. Footer CSS stacks columns below 768px and hides social text spans.

Screenshots retained: desktop header and footer/community CTA; tablet header; mobile header and open navigation. Requested viewport widths are browser overrides, **not bitmap widths**: captures exclude scrollbar/chrome and may be scaled (see README dimensions). Browser captures are visibly soft; use DOM/CSS for exact values. Full-page capture failed. Separate gallery/community photography and mobile/tablet footer captures were not reliably obtained; mislabeled trial captures are excluded. Lazy image metadata initially showed zero natural dimensions for many gallery images, so successful photographic rendering is unverified. Responsive observations combine verified DOM/CSS with available screenshots; this is not full visual QA.

## Accessibility and product direction

The homepage includes a skip link, named menu button, descriptive image alternatives and text status labels. No full accessibility conformance claim is made. White on #399BA4 is below AA normal-text contrast (see DESIGN_SYSTEM contrast table); small status text, animation, image-based testimonials and muted text need independent review. Homepage live pills include a blinking CSS animation; the application should use static state cues and respect reduced motion.

Proposed Hub direction: preserve the original emblem; readable navy actions with teal identity details; warm gold accents; Amiri editorial headings and Open Sans task text; generous spacing, human professional profiles and clear programme context. Prioritise mentor discovery, relationship context and actionable next steps over decorative metrics. Dark theme is an application extension, not an extracted official theme. No application screens were produced.

## Unresolved

Confirm formal palette roles, legal name, logo usage rights/vector masters and variants, preferred heading family, dark-theme approval and photography consent. Complete missing visual captures and manual keyboard/screen-reader/zoom checks. Current evidence supports a foundation with explicitly documented limitations, not unconditional completion of every acceptance criterion.
