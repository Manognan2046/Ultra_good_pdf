# Kridaz deck progress

## Completed

- Step 1: reusable component library C1–C23 in `components.html`.
- Shared 1280×720 slide shell, palette, typography, backgrounds and print rules in `styles.css`.
- Verified the component templates and previews; every inline SVG has a `viewBox`. Added original cricket-ground, football-pitch and ground-discovery SVGs under `assets/generated/`; regenerated and checked their XML, viewBoxes, 2px strokes and integer geometry.
- Slides 4–6: authored in `slides_04-06.html` with the guide's distinct layouts, backgrounds and hero visuals.
- Slides 4–6 passed the guide's content and markup QA; browser checks confirmed 1280×720 dimensions and no internal content overflow.
- Slides 7–9: authored in `slides_07-09.html` with the comparison matrix, dark convergence reveal and four-persona strip.
- Slides 7–9 passed the guide's content and markup QA; browser checks confirmed 1280×720 dimensions, no internal overflow and aligned convergence circles/headings. Slide 8 circle labels and supporting lists are centered; slide 9 persona bullets are vertically distributed to use the available card height.
- Updated the design guide with slide 1–2 inspired green hero lift and neutral supporting shadows, balanced-content spacing guidance, and sports-visual usage. Added C19 Sports-ground window, C20 Football, and generated-art references C21–C23.
- Added a guide rule to inspect each render and fill substantial unintended gaps with relevant existing assets first, or bespoke source-grounded artwork when needed; avoid decorative filler and preserve the layout/readability.
- Slides 10–12: authored in `slides_10-12.html` with the 15-module launcher, nine-layer technology stack and sprint loop/timeline. Slides 10 and 11 are dense content slides; the guide marks slide 11 dense to preserve all nine source rows.
- Slides 10–12 passed structural and browser QA: 15 module tiles, four spotlight markers, nine stack layers with nine aligned reasons, three timeline phases, four centered cycle labels, required headings/footers, 1280×720 sections and 34px footer clearance. No internal overflow was detected.
- Follow-up spacing pass: slide 4 problem chains/icons are vertically centered within their panels; slide 12 timeline phase text is vertically centered within its cards. Browser checks confirmed balanced positioning and no overflow.
- Slide 12 cycle arrows on the right now follow the downward sprint flow and end visibly above the Build and Weekly demo nodes instead of being obscured by them. Browser inspection confirmed all four cycle nodes and arrow paths remain within the slide.

- Slides 13–15: authored in `slides_13-15.html` with the four-tier architecture, ten-table ER map and six-step booking sequence. Slides 14–15 are marked dense to preserve all source fields and booking details. Slide 15 uses the existing C21 cricket-ground illustration as a small source-lane anchor.
- Slides 13–15 passed static and browser QA: four architecture tiers, fourteen technology/service nodes, ten ER cards with relation connectors, six sequence messages, loaded ground art, 1280×720 sections, 34px footer clearance and no detected layout overflow. SVGs have viewBoxes, 2px strokes and integer geometry.
- Slides 16–18: authored in `slides_16-18.html` with a dark live-scoring console and six-node event flow, a four-role use-case map, and four labelled HTML phone mockups for venue discovery, booking, wallet and community.
- Slides 16–18 passed guide QA: all required slide content is present, no placeholder headings/empty containers/truncated copy, ten inline SVGs have viewBoxes and 2px strokes, and browser checks confirmed 1280×720 sections with no clipped elements or content overflow. The cricket-ground artwork loads on slides 16 and 18.
- Slides 19–21: authored in `slides_19-21.html` with a Pro Directory phone and filter sheet plus two KYC wizard cards, an analytics dashboard and scoring-console device mockup, and a four-stage booking journey with venue-owner tools and challenge chips.
- Slides 19–21 passed guide QA: all required content is present, no forbidden placeholders/empty containers/truncation, six inline SVGs have viewBoxes and 2px strokes. Chromium checks confirmed 1280×720 sections with no content overflow or elements outside the slide bounds; the slide 21 ground thumbnail loads within its frame.
- Slides 25–27: authored in `slides_25-27.html` using the hero split, browser + phone, and phone-fan layouts. Source-grounded UI mockups preserve the specified screen labels, metrics, evidence dates and figure captions.
- Slides 25–27 passed the guide's static QA and browser rendering checks at 1280×720: three slide sections, no placeholder headings, empty containers or truncated copy, required SVG viewBoxes and 2px strokes, and no detected slide overflow. Rendered screenshots were visually inspected.
- Slides 28–30: authored in `slides_28-30.html` with a commit timeline, three-pillar contribution profile, and role-adaptive KYC wizard. Commit colour represents feature area because individual branch ownership is not provided.
- Slides 28–30 passed static and browser QA: all eight commit hashes, six-day timeline, three KYC roles and steps are present; no placeholder headings, empty containers, truncated copy, missing SVG viewBoxes/2px strokes, clipping or viewport overflow. Rendered screenshots were inspected.

## Next

- Slides 22–24 are still missing and should be built before moving on to slides 31–33.

## Open questions

- References: slide 2 promises references, but `content.md` has no references slide or bibliography.
- Slide 34 storage label: source says S3; slides 11 and 13 say Cloudflare R2.
- Slide 28 commit branches: the source does not map each commit to a branch.
- Screenshot evidence exists in `deck_assets/`; check each figure against its assigned slide before using it.