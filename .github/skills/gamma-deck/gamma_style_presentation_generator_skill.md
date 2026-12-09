## name: gamma-deck
description: Generate modern, dynamic, editorial-grade 16:9 presentations inspired by Gamma.ai. Varies visual treatments, color accents, illustration styles, and structural layouts from slide to slide so no two consecutive slides look repetitive or monotonous. Use whenever asked to create a presentation, PPT, slide deck, or project demonstration.

# Dynamic Gamma-Style Presentation Architect (`SKILL.md`)

## 1. Anti-Monotony & Dynamic Variation Mandate (Core Rule)

Never apply a rigid, repetitive template or repeat the exact same illustration style, card grid, or visual rhythm across consecutive slides. Treat the deck like an **editorial magazine or live Gamma.ai presentation** where every slide earns attention through deliberate visual contrast:

* **No Back-to-Back Repetition:** Never use the same layout archetype, background treatment, or visual medium on two adjacent slides.

* **Vary Visual Mediums Across Slides:** Mix and alternate between:

  1. **Custom Isometric 2.5D Vector Scenes** (e.g., for hero titles or physical/system metaphors)

  2. **Clean Monoline / Duotone Iconography** (e.g., for 2×2 capability grids)

  3. **Interactive-Style UI Mockup Frames** (browser/phone cards, token/code pills, live status badges)

  4. **Data & Architecture Diagrams** (node-and-arrow pipelines, layered stack visuals, flowcharts)

  5. **Bold Typographic Stat / Pull-Quote Callouts** (oversized numbers, high-contrast dark-accent break slides, minimal comparison matrices)

* **Dynamic Surface & Accent Pacing:**

  * Keep a crisp, airy light-first foundation (`#FFFFFF` / `#F8FAFC`) for maximum readability, **but break the rhythm intentionally**—for example, use a soft tinted canvas (`#EFF6FF` or `#F0FDF4`) on a transition slide, or a high-contrast deep slate slide (`#0F172A` with vibrant accents) for a pivotal architecture/impact reveal before returning to bright white.

  * Anchor the deck with a cohesive primary palette (adapted to the topic), while letting secondary highlights shift naturally per section (e.g., Cobalt Blue for architecture, Emerald Mint for security/outcomes, Warm Amber for live demos/warnings).

## 2. Typography & Hierarchy

* **Eyebrow / Section Kicker:** `12px–13px`, `font-weight: 700`, `UPPERCASE`, `letter-spacing: 0.1em`, accent color—clean typographic label above the headline.

* **Slide Headline:** `32px–42px`, `font-weight: 800`, tight tracking (`-0.02em`), line-height `1.12` (`Plus Jakarta Sans` / `Inter`). Mix bold uppercase section headers with punchy sentence-case insight titles where appropriate.

* **Subtitle / Lead:** `16px–18px`, `font-weight: 400`, `#475569`, max 1–2 crisp lines.

* **Body Copy:** `15px–16px`, `line-height: 1.45`, formatted with bold lead-ins (`<strong>Concept:</strong> concise explanation`) rather than walls of text.

## 3. Creative Layout Menu (Rotate & Remix Freely)

Choose the layout that best fits each slide's story, ensuring strong structural variety across the deck:

1. **Asymmetric Hero Split (60/40):** Bold display title + metadata on the left; custom topic-relevant 2.5D vector scene or layered visual collage on the right.

2. **Editorial Narrative + 3-Pillar Strip:** Strong thesis statement at top + 3 distinct vertical columns with varied top accents or subtle card fills.

3. **2×2 Visual Grid + Bottom Demo Strip:** Four open quadrants with duotone/monoline icons and bold lead-ins, grounded by a full-width tinted `Demo path` or `Key takeaway` banner.

4. **Split Content + Custom Visual/Mockup (50/50):** Numbered `01 / 02 / 03` progression on one side; a bespoke SVG architecture diagram, code/token card, or browser/device frame on the other.

5. **Horizontal Chevron / Step Pipeline:** 4–5 connected sequential stages (`01 → 05`) flowing across the canvas with distinct node accents.

6. **High-Contrast Dark Break Slide (1–2 per deck max):** Deep `#0F172A` canvas with glowing `#38BDF8` / `#A3E635` accents for a major system reveal, live demo transition, or core metric spotlight.

7. **Anatomy / Component Breakdown:** Visual dissection on the left (stacked cards or exploded diagram) paired with a rule/flow sequence on the right.

8. **Evidence Matrix + Horizontal Story Bar:** Clean comparison/test table (`≤ 6` rows) paired with a 4-stage bottom progression (`Challenge → Root Cause → Solution → Outcome`).

## 4. Topic-Relevant Visual Craft

* **Context-Driven Artwork:** Always invent visual metaphors tailored to the user's subject (e.g., turfs, scoreboards, and player cards for sports; storefronts, keys, and API pipes for commerce; neural nodes and charts for AI/analytics)—never generic placeholder shapes.

* **SVG & Diagram Hygiene:** Give every inline `<svg>` an explicit `viewBox`, clean integer coordinates, zero overlapping text, and crisp `2px` strokes. Vary visual styles naturally (isometric scenes on opener/system slides, flat geometric/duotone icons on feature grids, sleek UI frames on product slides).

## 5. Copywriting & Layout Guardrails

* **Word Budget:** Target **40–75 words per slide**. Keep text punchy, scannable, and free of multi-sentence filler.

* **Bottom Callout Banners:** Use clean left-bordered callout bars (`border-left: 4px solid var(--accent)`) on technical/demo slides to spotlight actionable takeaways or verification notes.

* **Strict Viewport Lock:** Every `<section class="slide">` must be strictly \`1280