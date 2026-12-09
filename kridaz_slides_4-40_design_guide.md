# Kridaz deck: design guide for slides 4-40

Feed this file to the generator together with `content.md`, the HTML of slides 1-3 and the `gamma-deck` skill.
`content.md` is the source of truth for **text**. This guide is the source of truth for **layout, assets and variety**.

---

## 0. How to use this guide

1. Generate in **batches of 3 slides** (4-6, 7-9, ...). Never ask for all 37 at once.
2. For every slide, the model must follow the block below: archetype, background, hero asset, accent, "Keep" list.
3. After each batch run the QA checks in section 4 before continuing.
4. Look at slides 1-3 first. Match their illustration quality (custom SVG, UI mockups, real labels). Do not fall back to a plain card grid.
5. Match the visual depth of slides 1-2: use soft green lift for the hero illustration/window and restrained neutral shadows for supporting panels. Keep shadows broad, low-opacity and consistent; do not make every element float.
6. Balance the composition vertically as well as horizontally. Center short labels in their diagrams, distribute lists through their available panel height, and avoid accidental empty space below the main content. Preserve footer clearance and intentional negative space.
7. After laying out each slide, inspect the render for substantial unintended gaps. Fill useful open space with a relevant existing visual asset first; if none fits, create a bespoke illustration, diagram detail or labelled UI mockup that supports that slide's source content. Do not add decorative filler, repeat the same visual without purpose, invent facts, crowd a dense layout, or compromise the required archetype, readability or footer clearance. Intentional negative space is fine.
8. Let sports imagery reinforce the story: use a ground/pitch illustration, football, ball, goal or court detail where it naturally supports the slide. Treat these as small secondary cues unless the guide names a sport visual as the hero; never replace the specified archetype or crowd a dense diagram.

### Rhythm map (adjacent slides never share background, archetype or medium)

| # | BG | Archetype | Hero medium |
|---|----|-----------|-------------|
| 4 | white | 2x2 visual grid + banner | monoline icons + problem chain |
| 5 | mint | split 50/50 | UI checklist mockup |
| 6 | white | evidence matrix | paper cards + tech chips |
| 7 | blue | comparison matrix | app tiles + check/dash icons |
| 8 | **dark** | convergence reveal | 3-circle overlap diagram |
| 9 | white | 4-persona strip | illustrated role avatars |
| 10 | mint | launcher grid | 15 app-icon tiles |
| 11 | white | anatomy | isometric layered stack |
| 12 | blue | timeline + loop | roadmap rail + cycle ring |
| 13 | white | architecture diagram | node-and-arrow tiers |
| 14 | mint | ER diagram | 10 table cards + relation lines |
| 15 | white | sequence diagram | swim lanes + 300 s timer ring |
| 16 | **dark** | live console | cricket scoreboard + event flow |
| 17 | blue | actor diagram | stick-figure actors + use-case bubbles |
| 18 | white | phone row | 4 phone mockups |
| 19 | mint | mixed UI | filter bottom sheet + KYC wizard cards |
| 20 | amber tint | browser + device | dashboard window + scoring phone |
| 21 | white | chevron pipeline | 4 journey stages + owner panel |
| 22 | mint | banded rows | Own / Build / Solve bands + 4-of-15 mini grid |
| 23 | blue | stack walk-through | highlighted stack from slide 11 |
| 24 | white | problem vignettes | 3 mini illustrations |
| 25 | mint | hero split | name block + fanned screen deck |
| 26 | white | browser + phone | analytics window + directory phone |
| 27 | amber tint | phone fan | 3 tilted phones |
| 28 | blue | branch timeline | git graph on a calendar rail |
| 29 | white | 3 pillars | pillar columns + scope chips |
| 30 | mint | wizard steps | 3 wizard frames + role/document chips |
| 31 | white | broadcast scene | scorer phone to spectator phones |
| 32 | blue | evidence timeline | 4 figure frames on a date rail |
| 33 | white | terminal | dark `git log` window |
| 34 | **dark** | layered architecture | stacked tiers + async lane |
| 35 | mint | hub-and-spoke | core ring + 3 domain nodes |
| 36 | white | pipeline + ledger | 6-stage line + balanced ledger table |
| 37 | blue | swim lanes | 2 lanes + notification toast |
| 38 | white | challenge matrix | 6 icon rows |
| 39 | mint | stat slide | oversized numbers + 3 pillars |
| 40 | **dark** | roadmap | 4-milestone timeline |

Four dark slides across 37 is above the skill's "1-2 per deck" suggestion, but they are spaced 8+ slides apart. Keep them.

### Palette and type (reuse from slides 1-3)
- Green `#147a50`, blue `#2563eb`, amber `#e5a33b`, coral `#e86e5b`, lime `#c5f36a`, deep green `#10241b`.
- Tints: mint `#f2f8f3`, blue `#f2f6fc`, amber `#fffbf2`.
- Font: Plus Jakarta Sans, fallback DejaVu Sans. Eyebrow 11-12px / 800 / uppercase. H1 32-38px / 800.
- Header kicker format: `KRIDAZ · INTERNSHIP PROJECT · N / 40`. Footer: `SAAVIK SOLUTIONS · SUMMER 2026` + page number.

### Section accent (the dot colour and top borders shift by chapter)
- 4-8 (context and gap): coral and green
- 9-20 (design): cobalt blue
- 21-33 (individual work): green, with amber on screen slides
- 34-38 (backend): cobalt and cyan
- 39-40 (closing): lime and emerald

---

## 1. Component library (build once, reuse everywhere)

Build and maintain these reusable entries in `components.html` before slide 4. Every slide then remixes them; append new IDs instead of replacing existing components.

| ID | Component | Used on |
|----|-----------|---------|
| C1 | Phone frame (rounded, notch, status bar) | 5, 18, 19, 20, 25, 27, 30, 31 |
| C2 | Browser frame (traffic-light dots, URL bar) | 20, 26 |
| C3 | Monoline icon set (venue, wallet, whistle, shield, chat, trophy, calendar, bank, lock, bell, database, queue, server, football) | 4, 9, 10, 17, 35, 36, 38 |
| C4 | Stat tile (big number + label) | 12, 22, 39 |
| C5 | Chip / pill (tech, status, hash) | everywhere |
| C6 | Node and arrow (rounded box, 2px stroke, arrowhead) | 13, 34, 36, 37 |
| C7 | Isometric slab (stack layer) | 11, 23, 34 |
| C8 | Table card (ER style, PK/FK marks) | 14 |
| C9 | Sequence lane (vertical lifelines, message arrows) | 15 |
| C10 | Terminal window | 33 |
| C11 | Toast notification | 37 |
| C12 | Wizard progress bar (1/3, 2/3, 3/3) | 19, 30 |
| C13 | Bottom sheet | 19, 26, 27 |
| C14 | Scoreboard (score, overs, CRR, batters, bowler) | 16, 20 |
| C15 | Ledger table (date, type, amount, balance, +/- colouring) | 18, 36 |
| C16 | Avatar (flat head-and-shoulders, 4 skin tones, role accessory) | 9, 17, 19, 25 |
| C17 | Isometric turf/court (from slide 1) | 4, 21, 40 |
| C18 | Timeline rail (line, dots, labels) | 12, 28, 32, 40 |
| C19 | Sports-ground window (framed isometric pitch, editorial header, green lift shadow) | 4, 9, 10, 18, 21 |
| C20 | Football (2px monoline ball icon) | 4, 9, 10, 17, 31, 40 |
| C21 | Isometric cricket ground (`assets/generated/cricket-ground-isometric.svg`) | 4, 15, 16, 20, 21, 31, 40 |
| C22 | Isometric football pitch (`assets/generated/football-pitch-isometric.svg`) | 10, 17, 18, 31, 40 |
| C23 | Ground-discovery browser window (`assets/generated/ground-discovery-window.svg`) | 10, 18, 21, 26 |

### Depth and sports-visual language
- **Hero lift:** use the shared soft green-tinted shadow on a single hero object, especially a framed ground/pitch scene or device window. It should echo slide 1's elevated ground artwork, not form a hard black drop shadow.
- **Supporting panels:** use a lighter neutral shadow like the layered windows/cards on slide 2. Keep table rows, small chips and diagram nodes mostly flat so the hierarchy stays clear.
- **Sports cues:** C19 and C20 are reusable starting points, not mandatory stickers. Adapt the ground art to cricket or football context already present in `content.md`; use a ball/goal/court cue when it helps identify the sport. Do not invent teams, scores, venues, or results.
- **Generated artwork:** the original 2.5D scenes in `assets/generated/` are reusable source SVGs; use the cricket pitch where a cricket or scoring context is explicit, the football field for multi-sport discovery, and the framed discovery window when a product/UI editorial visual fits. The window's sport labels are the source-provided Cricket, Football and Badminton filters. Keep SVGs as linked image assets or inline them when slide-local styling is needed; do not redraw a generic pitch.
- **Content balance:** center diagram labels within their shapes; distribute short lists vertically when a panel has spare height; keep peer panels aligned and leave a deliberate, consistent footer gap. Empty lower halves are a QA issue unless the layout explicitly uses negative space.

---

## 2. Rules for every slide

- 40-75 words of body copy per slide. Exceptions where the content genuinely needs more are marked **(dense)**.
- Every slide has **at least one non-text visual** from the list above. No plain 3-card grids.
- No "Detail N", "Step N" or "Card N" as headings. Use the real label from `content.md`.
- No empty containers.
- Callout bars only where `content.md` has a real note for that slide. Never a repeated generic line.
- No truncated text and no trailing "...". If it does not fit, tighten layout, not content.
- Viewport locked at 1280x720, `overflow:hidden`, nothing clipped.
- Do not use real brand logos for Playo, Hudle, Razorpay, etc. Use monogram badges or plain text chips.

---

## 3. Slide-by-slide guide

Format: **Layout / BG / Accent**, then **Asset**, then **Keep** (the content that must survive), then **Avoid**.

---

### Slide 4: Problem statement
- **Layout:** 2x2 visual grid + bottom banner. **BG:** white. **Accent:** coral.
- **Asset:** four quadrants, each with a monoline icon (two phones with a clash mark; shield with a question mark; wallet with a tangled arrow; scattered chat bubbles). Each quadrant shows a 3-chip chain: `Problem → Today → Effect`. Use a small C19 ground-window or C20 ball cue in the bottom banner as the sports anchor; keep the problem chains dominant.
- **Keep:** all 4 problems, their "what happens today" and "effect" text:
  - Fragmented slot booking (calls, notebooks or chats → same slot promised twice)
  - Unverified officials and coaches (word of mouth → hire without proof)
  - Manual money tracking (captains chase members, hand-tracked refunds → no view of who owes what)
  - Disconnected communities (scattered groups → skilled players and open slots rarely meet)
- **Avoid:** a table. Make the "Effect" chip the boldest element in each quadrant.

### Slide 5: Objectives
- **Layout:** split 50/50. **BG:** mint. **Accent:** green.
- **Asset:** left, six numbered objectives with a check icon each. Right, a phone mockup (C1) of a "Release checklist" card where each objective is a row with a green tick and its success criterion as a sub-line.
- **Keep:** 6 objectives and 6 criteria:
  - Online slot booking: live slot calendar, policy shown, pay to confirm
  - Prevent double booking: one slot can be confirmed only once
  - Verified professionals only: KYC approval before directory listing
  - Traceable money: every credit, debit and refund in a ledger
  - Connect players: teams, open games, messaging, leaderboard
  - Web and Android: one React codebase for both
- **Avoid:** repeating the criteria twice (left and right). Left holds the objective, right holds how it is judged.

### Slide 6: Literature survey, research papers
- **Layout:** evidence matrix. **BG:** white. **Accent:** blue, gap column in coral.
- **Asset:** four horizontal "paper" cards (document icon, citation number badge `[1]`-`[4]`). Each card has three zones: *Offers* (text), *Technology* (chips), *Gap* (coral-tinted strip with an exclamation icon).
- **Keep (dense):**
  - [1] Chatterjee et al., 2025: real-time slots, calendar scheduling, payments, owner and admin tools. HTML, CSS, Spring Boot, MySQL. Gap: mobile app is future work; evaluation mostly qualitative.
  - [2] Talath et al., 2025: separate user, ground owner and admin modules; owner approval. HTML, CSS, Java, MySQL. Gap: no payments or notifications; no measured results.
  - [3] Kamble, 2024: registration, venue booking, adding grounds and courts. React, Spring Boot, MySQL. Gap: little testing detail.
  - [4] Ardiansyah et al.: booking design with online payment, history and security measures. Web client-server design. Gap: not implemented or user tested.
- **Avoid:** a plain table.

### Slide 7: Literature survey, existing apps
- **Layout:** comparison matrix. **BG:** blue tint. **Accent:** green highlight on the Kridaz column.
- **Asset:** column headers are app tiles (monogram badges "Playo [5]", "Hudle [6]", and a lime-highlighted "Kridaz design" column). Cells use icons: filled green check = Listed/Yes, grey dash = Not seen, outlined amber clock = Planned.
- **Keep (dense):** all 7 feature rows and their values:
  - Venue booking: Listed / Listed / Yes
  - Finding players: Listed / Listed / Yes
  - Coaches or trainers: Listed / Not seen / Yes, after KYC
  - Split payment: Not seen / Listed / Planned automation
  - Skill rating: Not seen / Listed / Leaderboard
  - Verified match officials: Not seen / Not seen / Yes
  - Ball-by-ball cricket scoring: Not seen / Not seen / Yes
  - Footnote (required): "Based on App Store listings only. 'Not seen' does not prove the app lacks the feature."
- **Avoid:** claiming the competitors lack features. Keep the footnote visible.

### Slide 8: Research gap (dark break #1)
- **Layout:** convergence reveal. **BG:** deep green `#10241b`. **Accent:** lime + coral.
- **Asset:** three overlapping circles (Venn). Left circle "Already solved" (muted), middle circle "Weak in reviewed work" (coral outline), right circle "What Kridaz combines" (glowing lime). Arrows converge into the Kridaz circle. Center each short heading inside its circle; vertically center the three supporting lists in equal-height panels below so the lower half feels intentional, not vacant.
- **Keep:**
  - Already solved: online slot booking; owner and admin management; finding nearby players
  - Weak: no verification flow for match officials; match scoring not covered; limited testing evidence in the papers
  - Kridaz combines: KYC-verified professionals; live scoring and leaderboard; booking, wallet and community in one app
- **Avoid:** putting all nine bullets inside the circles. Use the circles as headers and list items beside or under them.

### Slide 9: Proposed solution by user
- **Layout:** four-persona strip. **BG:** white. **Accent:** four accents (green, blue, amber, coral).
- **Asset:** four tall role cards with a flat illustrated avatar (C16) on top: player with a ball, professional with a whistle, owner with a key, admin with a shield badge. Each card has a coloured top border and 3-4 icon-led bullet lines. Center the role identity and distribute bullets through the card height so short lists do not leave a large empty footer area; use C20 as the player's ball detail.
- **Keep:**
  - Players: search venues and book hourly slots; host or join games; manage team and wallet; follow the community and leaderboard
  - Professionals: register as umpire or coach; complete KYC; score matches; view analytics dashboard
  - Venue owners: verify the venue; publish hours and slots; receive bookings and payouts; track occupancy and earnings
  - Administrators: approve KYC; moderate content; oversee venue inventory

### Slide 10: Platform scope, 15 modules
- **Layout:** launcher grid. **BG:** mint. **Accent:** green.
- **Asset:** a 5 x 3 grid of app-icon tiles like a phone home screen. Each tile has a monoline icon, module name, and a one-line purpose. A large "15" badge sits in the header area. Keep each sport icon relevant to its module; use a small C23 ground-discovery window or C22 football pitch as an editorial anchor, not as an extra tile.
- **Keep (dense):** exactly 15 modules and purposes:
  - Home: feed, upcoming games
  - Venue Bookings: discovery, slots, payment
  - Community: feed, reels, stories
  - Games: browse and host
  - Players: nearby discovery
  - Profile: avatar, status, stats
  - Messages: real-time chat
  - My Team: roster and invites
  - My Bookings: history, cancellation
  - My Hosted Games: games the user hosts
  - My Joined Games: games the user joined
  - Global Leaderboard: player rankings
  - My Wallet: credits and ledger
  - Scoring: ball-by-ball scoring
  - Role Dashboard: professional and owner analytics
- **Avoid:** the blank "-" cell from the table. Tag the tiles used by slides 22-23 (Venue Bookings, My Bookings, My Wallet, Role Dashboard) with a tiny dot, to set up the later "4 of 15".

### Slide 11: Technology stack (dense)
- **Layout:** anatomy breakdown. **BG:** white. **Accent:** blue.
- **Asset:** left, an isometric stack (C7) of 9 slabs, one per layer, tallest labels first. Right, a compact "why" list aligned to each slab with leader lines.
- **Keep (dense):**
  - Frontend: React 18, Vite (reusable components, fast builds)
  - State and data: Redux Toolkit, RTK Query (global state, API caching and refresh)
  - Styling: Tailwind CSS (mobile-first design)
  - Backend: Node.js, Express.js, JWT, Zod (REST API, login and roles, validation)
  - Database: PostgreSQL, Prisma (relational data, typed queries)
  - Cache and locks: Redis (slot locks and caching)
  - Real time: Socket.io (messages and live scores)
  - Mobile: Capacitor 8, Capgo (Android build and over-the-air updates)
  - Services: Razorpay, Cloudflare R2 (payments; media and documents)

### Slide 12: Approach, one-week Agile sprints
- **Layout:** timeline + loop. **BG:** blue tint. **Accent:** amber.
- **Asset:** left, a circular 4-step loop (Sprint planning → Build with daily stand-ups → Weekly demo → Review and adjust). Right, a horizontal timeline rail (C18) with three phase blocks. Bottom, a tiny git branch diagram (personal branches merging into `version3`, then `main`).
- **Keep:**
  - May 1 to 15: codebase study, design tokens, setup, wireframes
  - May 16 to 31: Pro Directory, HostGame, Community, Team popups, analytics dashboard
  - June 1 onwards: API integration, KYC, scoring, wallet and owner screens
  - Workflow: Git personal branches, merged into version3 and main after review

### Slide 13: System architecture
- **Layout:** architecture diagram. **BG:** white. **Accent:** cobalt.
- **Asset:** four horizontal tiers connected by arrows: Clients → State layer → API layer → Infrastructure and services. The last tier has four small service nodes (PostgreSQL + Prisma, Redis, Razorpay, Cloudflare R2).
- **Keep:**
  - Clients: React web app (role-based routes), Capacitor Android app
  - State layer: Redux Toolkit, RTK Query, Socket.io client
  - API layer: Express.js API, JWT role guards, Zod validation, REST, Socket.io rooms
  - Infrastructure: PostgreSQL + Prisma, Redis (locks, cache), Razorpay (payments), Cloudflare R2 (files)
  - Callout (real note): "Clients never access the database directly. Every request goes through the API."
- **Avoid:** making it look like slide 34. This one is a light, front-end-oriented view. Slide 34 is the dark backend view.

### Slide 14: Database design, 10 main tables (dense)
- **Layout:** ER diagram. **BG:** mint. **Accent:** green.
- **Asset:** 10 ER table cards (C8) with `Users` as a large central card. Relation lines with crow's-foot ends: RoleProfiles belongs to Users; Venues owned by a user; SlotBookings links user and venue; Teams led by a user; Games uses a booking; MatchScores belongs to a game; Wallet Transactions belongs to a user; ReelsStories and Messages created by users.
- **Keep (dense):** table names plus key fields:
  - Users: name, phone, email, avatar
  - RoleProfiles: role, kycStatus, documents
  - Venues: sports, hours, price, policy
  - SlotBookings: date, time, status, amount
  - Teams: captain, name, sport
  - Games: host, slot, players needed
  - MatchScores: innings, over, ball, runs
  - Wallet Transactions: type, amount, balance
  - ReelsStories: media, body, timestamps
  - Messages: media, body, timestamps
- **Avoid:** crossing lines. Place tables so the lines never intersect.

### Slide 15: Slot booking sequence (dense)
- **Layout:** sequence diagram. **BG:** white. **Accent:** blue + amber.
- **Asset:** five lifelines (Player, API, Redis, Database, Razorpay) with six numbered message arrows. A circular countdown ring labelled "300 s" next to the Redis lock step. A status badge strip `HELD → CONFIRMED`. A small C21 isometric ground can anchor the player/source lane, but keep the message flow primary.
- **Keep:**
  - 1 Select venue, date, slot → 2 API locks slot in Redis (300 s) → 3 Booking saved as HELD → 4 Razorpay payment → 5 Webhook confirms payment → 6 Status CONFIRMED
  - Why a lock: two players may choose the same slot at once. Only one can hold it.
  - Final safeguard: a unique database constraint stops a second confirmation.
  - Settlement: the design holds funds and releases them to the owner after the match.

### Slide 16: Live scoring sequence (dark break #2)
- **Layout:** live console. **BG:** deep green. **Accent:** lime + amber.
- **Asset:** a cricket scoreboard (C14) on the left, glowing, with a low-contrast C21 ground silhouette behind it. A 6-node flow on the right or bottom with small icons: scorer tap → Socket.io → validate → database → match room broadcast → spectator screens.
- **Keep:**
  - Steps: 1 Scorer taps run or wicket → 2 Socket.io sends ball event → 3 Server validates → 4 Ball saved in database → 5 Score broadcast to match room → 6 Spectator screens update
  - Supports runs 0 to 6, wicket, wide, no-ball, bye, undo and end over
  - Redis caches the live scoreboard
  - Leaderboard totals update at the end of an innings
- **Avoid:** reusing this scoreboard design on slide 20. There it is a phone console, here it is a stadium-style board.

### Slide 17: Use cases by role
- **Layout:** actor diagram. **BG:** blue tint. **Accent:** four accents.
- **Asset:** four stick-figure or avatar actors on the left edge. Each connects with lines to rounded use-case bubbles inside a large "Kridaz platform" boundary box. Use a small C20 ball beside the player's actor and an optional C22 field silhouette in the boundary background; keep every connector legible and avoid decorating the use-case bubbles.
- **Keep:**
  - Player: book venues, host or join games, manage team and wallet, use community, search professionals, view scores
  - Sports professional: register and complete KYC, score matches, view analytics dashboard
  - Venue owner: complete KYC, manage venue and slots, view analytics
  - Platform admin: approve KYC, moderate the platform, oversee venues

### Slide 18: Screens, booking and wallet
- **Layout:** phone row. **BG:** white. **Accent:** green.
- **Asset:** four phone mockups (C1) at slightly staggered heights, each with a caption. Build the screens as HTML so the data matches. Leave a clearly marked slot where real screenshots can be dropped in later. Use C23 as a small venue-discovery window or C21 behind the venue/slot mockup; show C22/football only in the sports-filter context.
- **Keep (dense):**
  - Venue listing: Green Arena Turf (Gachibowli, ₹1,200/hr, ★ 4.6), Striker's Ground (Madhapur, ₹900/hr, ★ 4.4), filters All, Cricket, Football, Badminton
  - Slot booking: date selector Mon 8 to Fri 12, 60-min slot grid, "2 slots • Tue 9" ₹2,400, "Confirm & Pay securely"
  - Wallet ledger: available credits ₹1,850 (+Add money); Refund Green Arena +₹600; Slot booking -₹2,400; Top-up via Razorpay +₹3,000; Game split Hawks -₹171
  - Community feed: Feed, Reels, Followers, Groups; posts by Arjun R. and Imran S.

### Slide 19: Screens, Pro Directory and registration
- **Layout:** mixed UI. **BG:** mint. **Accent:** blue + amber.
- **Asset:** one phone showing the Pro Directory with a **bottom sheet** (C13) open for filters; two stacked wizard cards (C12) for KYC step 1/3 and step 3/3. Do not repeat the four-phone row from slide 18.
- **Keep (dense):**
  - Pro Directory: "THE PRO DIRECTORY", 500+ Active Pros, 98% Success Rate, Available Experts (Marcus Chen, Elena Rodriguez, Sarah Jenkins, David Okoro), Professional Onboarding, Verified by Kridaz
  - Filters: Specialty (Coach, Umpire, Analyst, Nutrition); Minimum rating (4.0+, 4.5+, 5.0); Availability (This week, Remote only); "Show 24 experts"
  - KYC step 1/3: role selection (Umpire, Coach, Venue Owner), full name Rahul Verma, domain Cricket • Match officiating, experience 6 years, mobile number and OTP
  - KYC step 3/3: pending admin approval banner, account holder, bank account number, IFSC code, UPI ID (payout), "Submit for verification"

### Slide 20: Screens, dashboard and scoring
- **Layout:** browser + device. **BG:** amber tint. **Accent:** amber + green.
- **Asset:** a browser frame (C2) with the Umpire Analytics Dashboard on the left (KPI strip + 3 small trend charts as SVG). A phone with the scoring console on the right, with the 12 input buttons in a keypad grid.
- **Keep (dense):**
  - Umpire Analytics Dashboard (last 30 days): Matches Officiated 42, Avg. Rating 4.7, Occupancy 78%, Earnings ₹36,400, Reviews 118; Matches, Occupancy and Money trends; Export Report
  - Scoring console: Falcons vs Titans (T20 • Live • Innings 1), 128/3 (Overs 14.2, CRR 8.93); Striker A. Reddy 54*, Non-striker K. Rao 21, Bowler S. Ali 2/24
  - Buttons: 0, 1, 2, 3, 4, 6, W, Wd, Nb, Bye, Undo, End Over
- **Avoid:** making the dashboard the same crop as slide 26. Here it is small context. The scoring console is the star.

### Slide 21: My contribution, the booking journey (Manognan)
- **Layout:** chevron pipeline. **BG:** white. **Accent:** green.
- **Asset:** header strip "Manognan · 4 MODULES". Four chevron stages (01 to 04) each with a mini UI thumbnail. Below, a "Venue-owner experience" panel with three icon tiles. A small row of 3 challenge chips at the bottom. Let a cropped C23 window or C21 pitch anchor the venue-discovery stage without obscuring the journey.
- **Keep:**
  - 01 Find a venue: discovery with sport filters, ratings and operating hours
  - 02 Choose a slot: available, booked and selected states with live price summary
  - 03 Confirm booking: slot selection connected to payment confirmation and My Bookings
  - 04 Track the wallet: credit ledger for top-ups, debits and refunds
  - Owner tools: owner dashboard + slot-management interfaces; Open / Block (control slot availability); View bookings (see upcoming reservations); Track occupancy (understand venue usage)
  - Challenges: real-time slot consistency; clear refunds and partial payments; owner tables on smaller screens

### Slide 22: My contribution, what I owned, built and solved (Manognan)
- **Layout:** banded rows. **BG:** mint. **Accent:** green.
- **Asset:** three horizontal bands (Discovery + Booking, Wallet + Ledger, Venue-owner tools). Each band reads left to right: **Owned → Built → Solved**, with a small icon on each. On the right, the 15-tile mini grid from slide 10 with 4 tiles lit up, labelled "4 of 15 modules".
- **Keep:**
  - Discovery + Booking: owned turf discovery and ground-booking screens → sport filters, ratings and hours; interactive slot states + live price; payment confirmation + My Bookings → handled availability consistency when others book at the same time
  - Wallet + Ledger: owned wallet and credit-ledger interface → top-ups, debits and refunds as clear wallet transactions → made refunds and partial payments easier to understand
  - Venue-owner tools: owned owner dashboard and slot management → open / block slots, view bookings, track occupancy → owner tables work on smaller screens
  - Scope: 4 of 15 modules (Venue Bookings, My Bookings, My Wallet, Venue-owner Dashboard). Integrated RTK Query endpoints for venues, slots, bookings and wallet transactions.
  - Evidence: commits dated May 30 to June 2, 2026

### Slide 23: How my modules fit the tech stack (Manognan)
- **Layout:** stack walk-through. **BG:** blue tint. **Accent:** cobalt.
- **Asset:** reuse the isometric stack (C7) from slide 11 but show only 4 layers, numbered 1-4, with the others greyed out. Right, a "What this meant for my work" quote card.
- **Keep:**
  - Subtitle: Kridaz platform architecture; my contribution is web UI + venue, booking and wallet API integration
  - 1 UI: React 18 + Vite, Tailwind CSS (discovery, slots, wallet, owner dashboard)
  - 2 State + API: Redux Toolkit, RTK Query (endpoints for venues, slots, bookings, wallet transactions)
  - 3 Service: Express.js REST API, JWT + Zod (authenticated requests, validated inputs)
  - 4 Data + locks: PostgreSQL + Prisma, Redis (relational records, slot locks, caching)
  - Takeaway: build the experience; let the API own shared data. Shared server state could be cached and refreshed; Redis provided platform-level slot locking and caching.
  - Scope: 4 of 15 modules

### Slide 24: How I tackled the tricky parts (Manognan)
- **Layout:** problem vignettes. **BG:** white. **Accent:** coral to green.
- **Asset:** three cards. Each has a small illustration at the top: two cursors reaching for one slot; a ledger with highlighted rows; a wide table collapsing into stacked cards. Under each: **Problem → Approach → Result** as three labelled lines.
- **Keep:**
  - Availability race: two users may try the same slot → show slot states, submit booking through the API, server-side Redis slot lock protects shared availability, refresh slot data → Result: fewer stale choices; booking status stays consistent
  - Unclear wallet entries: refunds and partial payments can be confusing → keep top-ups, debits and refunds distinct; make amount and type easy to scan → Result: players can follow where credits went
  - Dense owner tables: many controls and booking details → group owner tasks around open / block slots, bookings, occupancy; keep dashboard usable on small screens → Result: owners find common actions more easily
  - Summary pill: make availability trustworthy, money movements understandable, owner actions easy to reach

### Slide 25: Individual contribution, Abhiram Karthik Bhaskara
- **Layout:** hero split 60/40. **BG:** mint. **Accent:** blue.
- **Asset:** left, large name block, focus line and 5 responsibilities. Right, a fanned deck of 5 small screen thumbnails (Pro Directory, Umpire Analytics, HostGame and Booking, Community and Team, Profile and migration). Evidence badge in the corner.
- **Keep:**
  - Focus: frontend and mobile-web development across directory, analytics, booking and community
  - Responsibilities: modernised Pro Directory with responsive filters and refined typography; redesigned Coach Performance Overview into the Umpire Analytics Dashboard; refined HostGame and Ground Booking for mobile; delivered mobile-responsive Community page and Team management popups; updated profile avatar status UI and migrated personal-branch changes into the version3 feature-directory structure
  - Key deliveries: Pro Directory (hero, filters, sorting, verified cards); Umpire Analytics (KPI cards, trend charts, match history, ratings breakdown); HostGame and Ground Booking mobile flows; Community and Team responsive feed and popups; Profile avatar status update and version3 migration
  - Evidence: 8 verified commits (May 16 to June 1, 2026); branches abhiram, version3 and main

### Slide 26: Feature delivery, Pro Directory and analytics (Abhiram)
- **Layout:** browser + phone. **BG:** white. **Accent:** blue.
- **Asset:** left, a phone with the Pro Directory (hero stats, expert cards, filter bottom sheet). Right, a browser frame with the Umpire Analytics Dashboard (KPI cards, trend charts, ratings breakdown). A small "BUILD YOUR LEGACY." CTA banner with three benefit chips. Add figure captions "Fig. 5.12" and "Fig. 5.13" under the frames.
- **Keep:**
  - Subtitle: frontend improvements documented in Abhiram's internship report Sections 5.2 and 5.4
  - Pro Directory: hero statistics and professional search; verified expert cards (specialty, credentials, location, starting rate); specialty, minimum-rating and availability filters; sort by rating; mobile filters via bottom sheet
  - Umpire Analytics: five KPI cards (matches, rating, occupancy, earnings, reviews); trend charts, recent match history, ratings breakdown, Export Report
  - Professional Coaches page "BUILD YOUR LEGACY." CTA with Manage Roster, Attract Athletes, Host Masterclasses
- **Avoid:** copying slide 20's dashboard crop. Show the ratings breakdown and match history here.

### Slide 27: Mobile experience, Community, Team and profile UI (Abhiram)
- **Layout:** phone fan. **BG:** amber tint. **Accent:** amber + coral.
- **Asset:** three phones fanned at tilted angles (Team invite popup, Wallet ledger, Community feed), captions "Fig. 5.14 to 5.16". Two short text columns beside them: Delivered and Challenges.
- **Keep:**
  - Delivered: Community feed redesign with reels, stories, followers, groups, likes, comments and sharing; mobile-responsive Team popup with captain badge, roster, roles and player search/invite; profile avatar status UI update; HostGame and Ground Booking refinements for mobile
  - Challenges: kept dense professional cards, analytics tables and popups readable and tappable on phones; migrated personal-branch changes into version3 feature directories without losing history

### Slide 28: Abhiram's GitHub contribution trail
- **Layout:** branch timeline. **BG:** blue tint. **Accent:** cobalt with 3 branch colours.
- **Asset:** a horizontal calendar rail May 16 to Jun 1. Dots for each commit sit on three coloured lanes (abhiram, version3, main), with a short hash chip and label above each dot. Six feature-area legend chips below.
- **Keep (dense):**
  - May 16 `881c9b6` Pro Directory modernization
  - May 18 `ce8f379` HostGame & booking mobile refinements
  - May 19 `03381a4` Community and Team popup redesign
  - May 19 `d1dc2b2` Migration into version3 feature directories
  - May 28 `512338b` Umpire Analytics Dashboard redesign
  - May 28 `ca11cb6` Professional overview request UI
  - May 30 `b672bd3` Profile avatar status UI
  - Jun 1 `539a014` Pro Directory layout refinement
  - Feature areas: Pro Directory, HostGame and Ground Booking, Community and Team, Umpire Analytics, Profile, Code organisation
  - Summary: 8 commits across 6 distinct days (May 16 to June 1, 2026) across branches main, version3 and abhiram
- **Note:** the content does not say which commit lives on which branch. Colour lanes by feature area instead unless you confirm the branches.

### Slide 29: Individual contribution, Jay Shreeram Yeraballi
- **Layout:** editorial thesis + 3 pillars. **BG:** white. **Accent:** green.
- **Asset:** a one-line focus statement across the top. Three pillar columns with top accents (blue, amber, green) and icons: Onboarding (shield), Live scoring (scoreboard), Integration (plug + Android). Bottom strip: 3 challenge chips and a scope chip row.
- **Keep:**
  - Focus: role onboarding, live scoring and client-server integration
  - Responsibilities: multi-role KYC registration and verification; ball-by-ball cricket scoring and Global Leaderboard interfaces; client integration with API and real-time services; Android build and device QA
  - Implementations: three-step onboarding (personal details with mobile OTP, document upload, admin approval and payout setup); role-specific document sets for Umpire, Coach and Venue Owner (NIS / BCCI / AIFF, GST and property documents); ball-by-ball scoring interface and Global Leaderboard UI; Socket.io live updates with rooms per match; RTK Query endpoints and cache tags, Socket.io client wiring, Capacitor 8 Android build
  - Challenges: one onboarding wizard adapting to three roles; scoreboard state consistent when messages arrive out of order; browser vs Android WebView differences
  - Scope: Scoring, Global Leaderboard, KYC onboarding, integration across all 15 modules

### Slide 30: Multi-role KYC onboarding (Jay)
- **Layout:** wizard steps. **BG:** mint. **Accent:** blue.
- **Asset:** three wizard frames (C12) in a row with progress bars 1/3, 2/3, 3/3. A small "3 ROLES, 3 STEPS" badge. Under the frames, a role switcher strip (Umpire, Coach, Venue Owner) with an arrow to a single reusable wizard.
- **Keep:**
  - 01 Details & OTP: select role (Umpire, Coach or Venue Owner); capture personal and domain details; verify mobile number using OTP
  - 02 Documents: upload role-specific documents; government ID for all roles; professional certificates / venue documents as applicable
  - 03 Approval & Payout: show admin-review status; collect bank, IFSC and UPI details; support approval and payout onboarding
  - Implementation challenge: one reusable wizard that adapts fields and document requirements to three roles instead of three separate flows

### Slide 31: Live scoring and platform integration (Jay)
- **Layout:** broadcast scene. **BG:** white. **Accent:** cobalt + green.
- **Asset:** an illustration: one scorer phone on the left sending radiating "ball event" arcs to a central "Match room" node, which fans out to three spectator phones. Use the C20 ball as the event marker on the broadcast arc and a faint C21 pitch below the scene. A bottom strip shows an Android device icon with the chip "Capacitor 8 Android build and device QA". The 5-node flow is a thin line under the scene, not the main visual.
- **Keep:**
  - Ball-by-ball scoring: runs, wickets and extras interface; Global Leaderboard UI; live score updates through Socket.io rooms per match
  - Client-server integration: RTK Query endpoints for server data and mutations; Socket.io client wiring; integration across the platform's 15 modules
  - Flow: Scorer UI (run / wicket / extra) → Socket.io (ball event) → Server (validate & persist) → Match room (broadcast update) → Spectators (updated scoreboard)
  - Mobile delivery: Capacitor 8 Android build and device QA; challenges: scoreboard consistency when events arrive out of order; browser vs Android WebView differences
- **Avoid:** copying slide 16's dark scoreboard. This is a light scene showing who sends and who receives.

### Slide 32: UI improvements, collaboration and testing evidence (Jay)
- **Layout:** evidence timeline. **BG:** blue tint. **Accent:** amber.
- **Asset:** a date rail with four "figure frames" (placeholder screenshot boxes with figure labels): Fig. 7.7 (19 May), Fig. 7.8 (23 May), Fig. 7.9 (25-28 May), Fig. 7.10 (26 May). Left, a checklist of the 6 work items with icons.
- **Keep:**
  - Subtitle: documented team activity from May 19-28, 2026
  - Work: updated colours and UI elements across pages; refined typography, Scorer and Pros icons, and card gradients; created page-specific pop-ups; collaborated with Abhiram on dashboard improvements; contributed to visual refinement of the Professionals dashboard; tested the venue page, documented bugs and shared the report
  - Fig. 7.7: 19 May 2026, UI colour updates and pop-ups
  - Fig. 7.8: 23 May 2026, collaboration with Abhiram on dashboard improvements
  - Fig. 7.9: 25-28 May 2026, venue-page testing, issue identification and reporting
  - Fig. 7.10: 26 May 2026, joint development and visual refinement of the Professionals dashboard
- **Avoid:** inventing screenshots. If real figure images are unavailable, use labelled empty frames and say so in the notes.

### Slide 33: GitHub contribution trail (Jay)
- **Layout:** terminal. **BG:** white (the terminal card is dark). **Accent:** green on dark.
- **Asset:** a terminal window (C10) styled as `git log --oneline --author=8jayram4`. Each line has a coloured hash, a date and the message. Beside it, a small "5 commits" stat tile and a branch label `main`.
- **Keep:**
  - Subtitle: verified commits recorded under GitHub user 8jayram4, main branch, May 22-28, 2026
  - `1a0a17b` May 22 Updated colours and typography
  - `b71ad26` May 28 Updated UI elements, icons and theme colours
  - `1927390` May 28 Updated Scorer icon
  - `f326108` May 28 Reverted Scorer icon; retained Pros icon update
  - `eb69d89` May 28 Updated Scorer and Pros cards, gradients and icons
  - Notes: source is Internship Report Section 7.3, pages 19-19A. Merge commits also recorded on May 26-28 while syncing main and version3 into the Jay-Shreeram branch.

### Slide 34: Backend architecture and implemented features (dark break #3)
- **Layout:** layered architecture. **BG:** deep green. **Accent:** cyan `#38BDF8` + lime.
- **Asset:** four glowing tiers stacked vertically (Clients → API + real-time gateway → Domain modules → Data and storage). A second lane branches off the Domain tier into Notification service and Background workers, which publish to a Message broker (RabbitMQ, retries, DLQ). Edge labels on the arrows.
- **Keep:**
  - Subtitle: a REST API supported by WebSocket, notification and background-worker services
  - Clients: Web & Android (players, professionals, owners) → HTTPS / events
  - API + real-time gateway: REST controllers, WebSocket → validated calls
  - Domain modules: Identity, Venues, Bookings → persist / cache
  - Data & storage: DB, Redis, S3
  - Async: Notification service (API, consumers, dispatch); Background workers (outbox, scheduled jobs) → publish → Message broker (RabbitMQ, retries, DLQ)
  - How it fits: requests enter through the REST API, input is validated, authentication and role checks run before domain logic. WebSocket modules deliver supported live updates. Notifications and workers handle async work outside the request-response path.
  - Architecture note: service-oriented application architecture; domain modules share the backend runtime and supporting infrastructure
- **Check:** this slide says "S3" while slides 11 and 13 say Cloudflare R2. Confirm whether to write "S3-compatible (Cloudflare R2)" so the deck is consistent.

### Slide 35: Backend feature domains and shared capabilities
- **Layout:** hub-and-spoke. **BG:** mint. **Accent:** green + cobalt.
- **Asset:** a central ring labelled "Shared platform capabilities" with 10 small capability chips around it. Three domain nodes connected to the ring, each with an icon and its bullets.
- **Keep (dense, this slide may go to ~110 words):**
  - Identity & platform governance: authentication, authorization, user profiles; venue-owner identity, onboarding, verification; role/capability checks, admin governance, elevation, runtime kill switches
  - Venues, availability & commerce: venue onboarding, facility/court catalogue, media handling; slot inventory, rolling slot generation, booking lifecycle, waitlists; base and dynamic pricing / surge processing; payment callbacks, wallets, payouts, settlement, double-entry ledger
  - Community & sports: discovery, hosted games, matchmaking, teams, social connections; posts, reviews, reputation, ratings, live feeds, scoring; tournaments, academy-related modules, professional marketplace APIs for coaches, umpires and scorers
  - Shared capabilities (10 chips): request validation; structured and audit logging; rate limiting; idempotency for mutations; feature flags; caching; security middleware; API documentation; health/readiness probes; Prometheus and OpenTelemetry observability

### Slide 36: Booking, payment and financial processing
- **Layout:** pipeline + ledger. **BG:** white. **Accent:** cobalt + amber.
- **Asset:** a 6-stage horizontal line with icons (search, calendar, lock, card, ledger, bank). Below left, two short text blocks (Protection & consistency, Financial control). Below right, a small **double-entry ledger table** (C15) with matched debit and credit rows summing to zero.
- **Keep:**
  - Lifecycle: 1 Search (browse venues and courts) → 2 Availability (read slot inventory) → 3 Hold / Book (validate slot, create booking) → 4 Payment (process payment and callback) → 5 Ledger (record debit / credit entries) → 6 Settlement (payout and reconciliation)
  - Protection & consistency: idempotency helps prevent duplicate mutation effects; slot inventory and booking logic work together to reduce conflicting reservations; payment callbacks/webhooks update payment state
  - Financial control: the double-entry ledger records balanced financial movements; wallets, payouts and settlement are supported by scheduled reconciliation and integrity jobs
  - Note: the slot engine is shared by booking and pricing, so the availability decision and price shown are connected to the same booking workflow
- **Avoid:** invented ledger amounts that look like real transactions. Use clearly illustrative values like "Example".

### Slide 37: Verification, notifications and event processing
- **Layout:** swim lanes. **BG:** blue tint. **Accent:** cobalt + amber.
- **Asset:** two horizontal lanes. Top: Verification flow (4 nodes). Bottom: Operations flow (5 nodes) ending in a **notification toast** (C11). A row of reliability chips (retries, publisher confirms, dead-letter handling, graceful shutdown). An amber "scope" callout.
- **Keep:**
  - Verification flow: user / venue owner submits details → validation + role checks → verification workflow → approved / rejected status recorded
  - Operations flow: domain action (booking / payment) → outbox event written → RabbitMQ publish + confirm → consumer → dispatch → notification provider
  - Reliability: retries, publisher confirms, dead-letter handling and graceful shutdown help protect event delivery; scheduled workers support reconciliation and integrity checks; notification service separates API, consumer, dispatch and provider responsibilities
  - Real-time scope (must stay): documented WebSocket functionality includes booking-status updates and live notifications. Chat is described as potential in the WebSocket README, so it is not presented as a confirmed implemented feature.

### Slide 38: Challenges and design approach
- **Layout:** challenge matrix. **BG:** white. **Accent:** coral to green.
- **Asset:** six rows, each with a left icon (lock, phone, link, folder, branch, calendar), the challenge in a coral-tinted pill, an arrow, and the approach in a green-tinted pill.
- **Keep:**
  - Two payments for the same slot → Redis lock, transaction and unique constraint
  - Desktop-first screens broke on phones → mobile-first layouts, bottom sheets, larger touch targets
  - Client and server data mismatch → shared Zod schemas and constants
  - Moving work to a new folder structure → dedicated migration commit that kept history
  - Merge conflicts among three interns → module ownership, small commits, stand-ups
  - New stack and changing priorities → weekly planning and early demos
- **Avoid:** adding "Root cause" or "Outcome" columns. The content has none.

### Slide 39: Outcomes and learning
- **Layout:** stat slide. **BG:** mint. **Accent:** emerald + lime.
- **Asset:** top row of four oversized stat tiles (C4): **15** modules, **4** user types, **3 x 3** KYC roles and steps, **10** tables documented. Below, three pillar columns with icons. **The learning grid must not be empty.**
- **Keep:**
  - Project scope: 15 modules; 4 user types; 3 KYC roles with 3 steps each; 10 database tables documented
  - Technical learning: responsive design; state and API handling; real-time and payment concepts; monorepo structure
  - Team learning: agile sprints; Git branching and merging; bug reporting; demos and feedback
- **Avoid:** the old slide's "3 KYC roles x 3 steps" label crammed into a tile. Show "3 x 3" large and the explanation small.

### Slide 40: Future work (dark closing)
- **Layout:** roadmap. **BG:** deep green. **Accent:** lime.
- **Asset:** a horizontal roadmap rail (C18) with four milestone nodes, each with an icon: split payments (coins splitting), matchmaking (two linked avatars), tournaments (bracket), currencies (INR / USD / EUR chips). A faint C21 or C22 ground silhouette and a small C20 ball can sit behind the rail as low-contrast sports motifs. A closing line at the bottom echoing slide 2: "Fragmented sports, one connected platform."
- **Keep:**
  - Split payments: collect each team member's share automatically when a slot is booked
  - Matchmaking: suggest players and officials based on skill, location and availability
  - Tournaments: add fixtures, standings and performance trends over a season
  - Currencies: show prices and wallet balances in INR, USD and EUR

---

## 4. QA checklist (run after every batch)

Run this with a script, then check screenshots (the `artifact-emulator` skill can render them).

```
grep -nE "Detail [0-9]|Step [0-9]+</h3>|Card [0-9]" slides.html     # placeholder headings
grep -nE '<div class="[^"]*"></div>' slides.html                      # empty containers
grep -nE '(\.\.\.|…)</(p|li|td|span)>' slides.html                   # truncated text
grep -o "One connected journey: discover, book, play and learn" slides.html | wc -l   # should be 0 or 1
```

Manual checks:
- Each slide has an inline `<svg>` or a mockup (C1/C2) or a diagram. Count them.
- No two adjacent slides use the same layout class or background.
- Every number in the "Keep" list appears on the slide (₹ values, commit hashes, dates, percentages).
- No text clipped at 1280x720. No element overlapping its neighbour.

## 5. Open questions to settle before generating

1. **References are missing.** Slide 2 promises "references" in the closing chapter, and slides 6-7 cite [1] to [6], but `content.md` has no references slide. Either add a Slide 41 or tell me where the list should go.
2. **S3 vs Cloudflare R2** on slide 34 (see above).
3. **Real screenshots.** Slides 18-20, 26-27 and 32 refer to figures (5.12 to 5.16, 7.7 to 7.10). If you have the images, add them to the slots. Otherwise the model should build HTML mockups and label them as illustrative.
4. **Branch per commit** on slide 28 is not in the content. Confirm or colour by feature area.