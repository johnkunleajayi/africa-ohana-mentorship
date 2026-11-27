# Mentorship Hub design-system specification

Milestone 00 proposal, 12 November 2026. Authority and selector evidence: [BRAND_AUDIT.md](BRAND_AUDIT.md); machine-readable values: [DESIGN_TOKENS.json](DESIGN_TOKENS.json). **All application roles, states, layouts and components below are proposed**, even where their literal colour appears on the official site. Website observations are not a formal brand standard.

## Colour and themes

Verified observations: teal #399BA4 (plus header variant #399AA2), navy #14367C, ochre #BF741B, gold #D2B57C, brown #6F4A24, cyan #019CDC, green #2E7D4F and magenta #A8327A. Proposed hierarchy: teal identity, navy primary action, gold accent; the organisation has not verified those role names.

| Semantic role | Proposed light | Proposed dark |
|---|---|---|
| Canvas / surface / raised surface | #F7FAFA / #FFFFFF / #EDF5F5 | #101C25 / #172833 / #203743 |
| Primary / secondary text | #172833 / #475C68 | #F4F7F8 / #BDCCD3 |
| Decorative divider / control border | #D5E1E4 / #647986 | #36505E / #7895A5 |
| Primary action / text on action | #14367C / #FFFFFF | #9CC2FF / #101C25 |
| Primary hover / pressed | #102B63 / #0C204A | #BCD5FF / #82ACEC |
| Secondary action / hover | #FFFFFF / #EDF5F5 | #172833 / #203743 |
| Secondary action text / border | #14367C / #647986 | #F4F7F8 / #7895A5 |
| Accessible teal text/link / hover | #21656B / #194E53 | #83D5DC / #A2E3E8 |
| Selected surface / text | #E6F2F3 / #14367C | #203F50 / #F4F7F8 |
| Focus ring | #14367C | #D2B57C |
| Disabled surface / text | #E6ECEF / #657984 | #283C47 / #A3B4BC |
| Success text / surface | #1D623C / #EAF6EF | #9BE2B5 / #163B29 |
| Warning text / surface | #744306 / #FFF4DF | #F3D08F / #44351B |
| Danger text / surface | #A12636 / #FCECEF | #FFB3BD / #482430 |
| Information text / surface | #14367C / #EAF0FD | #9CC2FF / #1B3151 |

Secondary hover retains text; selected tabs include an underline and `aria-selected`. Links are underlined in body text. Disabled controls retain labels and explain unavailable actions; never reduce an entire card's opacity. Gold is for identity accents, with navy text where used as a surface. Do not use bright cyan or base teal for small white-text buttons. Use decorative borders separately from essential control boundaries. Dark theme changes semantic tokens, not the logo; use an unchanged white-backed logo plate pending an approved dark asset.

Contrast ratios are sRGB relative luminance calculations in VALIDATION.json. #FFFFFF on #399BA4 is approximately 3.28:1 (fails 4.5:1 normal text); white on navy is approximately 11.4:1. Proposed accessible variants are distinguished from official observed values. Ratios are pair-specific, not a conformance claim: validate actual text, opacity, gradients and focus adjacency during implementation. Disabled text is exempt from WCAG contrast but should remain readable.

## Typography

Verified website families and actual computed samples are in BRAND_AUDIT; no proprietary files are bundled. Proposed: Amiri 700 for display/section headings, Open Sans 400/600/700 for body and controls. Poppins remains a verified site family but is omitted from application defaults to reduce loading. Fallbacks: Georgia/serif headings, system-ui/sans-serif body. Use upstream licensed distributions and retain licences in a later milestone; do not copy system Georgia binaries.

| Role | Mobile → desktop size | Weight | Line height |
|---|---|---|---|
| Display | 36→48px | 700 | 1.15 |
| Page heading | 30→36px | 700 | 1.2 |
| Section heading | 24→28px | 700 | 1.3 |
| Card heading | 20px | 700 | 1.35 |
| Body / supporting | 16px / 14px | 400 | 1.6 / 1.5 |
| Label / caption | 14px / 12px | 600 / 400 | 1.4 / 1.5 |

Use rem units, fluid interpolation capped at the stated sizes, and no fixed-height text containers. Maintain 45–75 characters per line for reading. Critical instructions never rely on 12px captions. Preserve browser zoom and user text spacing; avoid uppercase paragraphs.

## Layout and density

Proposed 1200px content container, 1440px maximum for large work areas, 720px reading/forms, full-width mobile with 16px gutters; tablet 24px and desktop 32px gutters. Breakpoints: 640, 768, 1024, 1280px, chosen for application content rather than copied from Squarespace. Grid: 4/8/12 columns, 16/24px gaps. Single-column primary tasks on phones; discovery 1/2/3 cards as space allows. Do not hide essential actions at breakpoints.

Spacing scale: 0, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64px. Radii: controls 8px, cards 12px, panels/dialogs 16px, status chips 999px. Shadow: light `0 2px 12px #102B6314`, elevated `0 8px 24px #102B6324`; dark `0 8px 24px #00000040` with visible borders. Default row/control height 44px, comfortable table rows 56px; optional desktop compact rows 44px. Use whitespace and headings to organise tasks.

Desktop: public header and contextual application sidebar (256px proposed) with active item cue. Below 1024px, sidebar becomes labelled dismissible navigation drawer; return focus to trigger, Escape closes, focus trap only while modal, current page announced. No nested menu labyrinth. Mobile critical actions remain reachable without sticky overlays obscuring content or keyboard focus.

## Component contracts (all proposed)

Shared: theme tokens, body font, 44px preferred targets (WCAG AA minimum 24×24px with exceptions), 8px control radii, persistent labels, keyboard access and visible 2px focus outline with 2px separation. Use an inner contrasting halo when required; verify 3:1 adjacent contrast. States include default, hover, focus, active/selected, disabled, busy and invalid where applicable.

| Component | Visual and interaction specification |
|---|---|
| Buttons | Primary action colours above; secondary outlined surface; destructive uses danger pair. 12×20px padding; label plus optional 20px icon; busy preserves width and accessible name, suppress duplicate submit. |
| Text inputs | 44px min height, 12px padding, surface and control-border tokens, 1px border; error adds danger border, text and icon, never colour alone. Labels above, help and error below; keep entered values on failure. |
| Select controls | Same input geometry, visible chevron and selected value; prefer native controls where practical; custom listbox only with complete keyboard/announcement semantics. |
| Search fields | Leading 20px search icon, persistent label, explicit clear name, results count announced politely after updates; debounce later without losing focus. |
| Navigation / sidebar | Text labels and consistent 20px icons; active item selected surface plus marker; `aria-current`; role-aware groups must reflect server permissions, not enforce them. |
| Cards | Surface, 12px radius, 24px padding desktop/16px phone, subtle border; distinguish heading link from secondary actions; avoid nested interactive containers. |
| Tables | Semantic headers/caption, 56px rows, 16px cells, clear sorting labels and selected state. Responsive horizontal region with label or task-appropriate cards; preserve all essential information. |
| Tabs | 44px target, visible active underline plus text; arrow-key navigation and tab-panel association; use links for page navigation rather than fake tabs. |
| Dialogs | Surface/raised surface, max 560px, 24px padding, titled close action; focus management, Escape, scrollable body and focus return; explicit confirmation for destructive product actions. |
| Dropdown menus | Raised surface, 8px padding, 44px rows, separators; arrow keys, Escape and focus return; no hover-only access. |
| Status indicators | Semantic text/surface pair, icon plus readable state; 12×4px padding, 14px label. Never blink or imply verification through colour alone. |
| Notifications | Severity icon/text, message and explicit action; toast supplementary only, durable notification centre later; polite live region, urgent alert only when necessary; no essential auto-dismiss. |
| Empty states | Clear heading, one sentence and relevant action; distinguish no results, no data and lack of permission without exposing private existence. |
| Loading states | Stable geometry, short text and `aria-busy`; decorative skeleton hidden from accessibility tree; reduced-motion static placeholder, no fabricated progress. |
| Error states | Inline recovery plus page error summary linked to fields; preserve state, readable retry, safe correlation identifier; omit stack traces and private data. |
| Profile cards | Avatar 64px with non-image fallback, name/role and professional details only. Keep private contact details out; do not use photos to infer identity or eligibility. |
| Mentor discovery cards | Profile base plus expertise, languages, programme fit, approved status and honest capacity; explicit request action, textual unavailable state; avoid invented ratings. |
| Session cards | Date/time with named timezone, participants visible only to authorised users, provider label and clear join/reschedule actions; no public meeting URLs. |
| Programme cards | Title, model (cohort/continuous), eligibility, enrolment dates, duration, capacity status and next action; separate participant lifecycle from programme state. |

## Accessibility acceptance plan

Target [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/), not achieved merely by specifying tokens. Normal text 4.5:1, large text 3:1, essential non-text controls 3:1. Keyboard-operable controls, skip links, logical headings/landmarks, meaningful alternatives and accessible names. Focus must remain visible and unobscured; no positive tabindex. Do not require dragging alone. Allow paste/password managers and accessible authentication alternatives. Form errors identify the field and corrective action; consent is explicit, versioned and readable.

Test 200% text resize, 400% zoom/reflow to 320 CSS pixels, user text-spacing overrides, high contrast/forced colours, keyboard-only flows, screen readers, touch targets, and both themes. Respect `prefers-reduced-motion`, remove nonessential motion and blinking; provide captions/transcripts for future media. Use icons plus text for meaning. Validate rendered components, forms and error/recovery flows in later milestones; no frontend implementation or accessibility certification exists yet.

