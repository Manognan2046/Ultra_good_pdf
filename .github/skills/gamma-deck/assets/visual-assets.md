---
name: visual-assets
description: Generate, source, and organize bespoke, topic-relevant visual assets (custom SVG illustrations, isometric diagrams, duotone icons, UI mockups, and data charts) for presentations, websites, and documentation. Use whenever asked to create visuals, diagrams, icons, illustrations, or slide assets.
---

# Bespoke Visual Asset Architect

Create original, domain-specific visual assets that match the project's exact subject matter and palette—never generic clipart or repetitive placeholder shapes.

## 1. Asset Discovery First (Check Before Creating)
Before generating any new graphic:
1. Search `./assets/`, `./public/`, and `.github/skills/*/assets/` for existing `.svg`, `.png`, or `.webp` files.
2. Reuse and recolor existing project visuals first so the deck or app maintains visual continuity.
3. Save all newly generated standalone assets to `./assets/generated/` with descriptive kebab-case filenames (e.g., `kridaz-booking-flow.svg`, `stadium-hero-iso.svg`).

## 2. Choose the Right Medium for the Subject
Match the visual style to the concept—never use the same style for every asset:
- **2.5D Isometric Vector Scenes** *(Hero slides, system overviews, physical-to-digital concepts)*:
  - Build on a true **30° isometric grid** (`cos(30°) ≈ 0.866`, `sin(30°) = 0.5`) using a Python generator script or structured `<g transform="...">` layers so edges align cleanly.
  - Use 3-shade lighting per color family: **Top face** (light tint), **Left face** (primary mid-tone), **Right face** (deep shadow tone) with crisp `1.5px` dark-slate outlines (`#0F172A`).
  - Invent topic-specific props (e.g., cricket pitch/turf tiles, floodlights, and live scoreboard cards for sports; storefront awnings, shields, and API pipes for commerce).
- **Duotone Editorial Spot Illustrations** *(Section dividers, feature highlights)*:
  - Combine a soft organic background blob (`opacity: 0.14`) with crisp `2px` monoline foreground geometry and 1–2 solid accent fills.
- **Uniform Monoline UI Icons** *(2×2 grids, feature pillars, tables)*:
  - Use **Lucide Icons** (`https://unpkg.com/lucide@latest`) or strict `24×24` `viewBox` SVGs (`stroke-width="2"`, `stroke-linecap="round"`, `stroke-linejoin="round"`) inside `44×44px` rounded tinted badges (`border-radius: 12px`).
- **Architecture & Sequence Diagrams** *(Backend pipelines, API flows, state machines)*:
  - Use color-coded rounded nodes (`rx="12"`), orthogonal or smooth cubic-bezier connectors with `<marker>` arrowheads, and pill badges on edges (`REST`, `JWT`, `Redis Lock`, `Socket.io`).
- **Realistic UI / Device Mockup Frames** *(Product demos, mobile/web screens)*:
  - Render clean CSS browser bars (3 traffic-light dots + URL pill) or mobile frames with realistic domain data—never `Lorem ipsum`.

## 3. Precision Generation Rules (No Crooked SVGs)
- **Use Python for Complex Geometry:** When building isometric scenes, multi-node diagrams, or radial charts, write and run a quick Python script (`scripts/make_svg.py`) to compute exact polygon points and spacing, rather than guessing coordinates manually.
- **Mandatory SVG Hygiene:**
  - Always set explicit `viewBox="0 0 W H"` and `width="100%"`.
  - Keep minimum `16px` padding around all outer shapes so strokes never clip at the edge.
  - Never overlap text labels with lines or shapes; place labels inside solid pills or clear whitespace.
  - Use `<defs>` for reusable `<linearGradient>`, drop shadows (`feDropShadow`), and `<marker>` arrowheads.

## 4. Color Harmony & Contrast
- Derive every asset's 3-color palette directly from the active presentation/app theme:
  1. **Primary Anchor** (e.g., Cobalt `#1D4ED8` or Deep Teal `#0F766E`)
  2. **Vibrant Accent** (e.g., Electric Lime `#84CC16` or Emerald `#10B981`)
  3. **Warm Highlight** (e.g., Amber `#F59E0B` or Coral `#F43F5E`)
- Ensure every label inside an SVG maintains at least **4.5:1** contrast against its backing fill.

## 5. Integration with `gamma-deck`
When invoked alongside `gamma-deck`, output a brief **Asset Plan** before writing `deck.html` so consecutive slides rotate across at least 3 distinct visual mediums (e.g., Slide 1: Isometric Hero → Slide 2: Duotone Icons → Slide 3: UI Mockup Frame → Slide 4: Architecture Pipeline).

## 6. Signature Shadow & Depth System
- **Isometric Floor Cast Shadows:** Ground every 2.5D isometric scene with a flat, unblurred isometric shadow polygon offset `+14px` X and `+18px` Y beneath the base platform, filled with `rgba(15, 23, 42, 0.08)` (never heavy black or blurry grey blobs).
- **3-Plane Directional Shading:** Give every 3D extruded shape 3 distinct light values—bright top face, mid-tone left face, and `20%` darker right shadow face—bounded by a crisp `1.5px` `#0F172A` stroke.
- **Layered Elevation Shadows (Cards & Mockups):** Apply dual-layer CSS shadows for realistic lift without harsh edges:
  - Subtle card lift: `box-shadow: 0 2px 6px rgba(15, 23, 42, 0.05), 0 12px 28px -6px rgba(15, 23, 42, 0.08);`
  - Hero / floating mockup lift: `box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06), 0 24px 48px -12px rgba(29, 78, 216, 0.14);`