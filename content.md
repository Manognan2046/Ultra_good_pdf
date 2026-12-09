### Slide 1

* **Header:** SUMMER INTERNSHIP 2026
* **Title:** One pitch. A more connected game.
* **Subtitle:** Introducing Kridaz - the unified sports platform.
* **Organization & Dates:** SAAVIK Solutions Pvt. Ltd. | May 1 - July 1, 2026
* **Presented By:**
* Chintamadhuka Manognan (014)
* Jay Shreeram Yeraballi (070)
* Abhiram Karthik Bhaskara (066)
* CSE Osmania University
* University College of Engineering (Autonomous), Osmania University


* **Graphic / Footer Labels:**
* KRIDAZ
* FIND A GROUND | BOOK A SLOT | PLAY TOGETHER
* VENUES • PLAYERS • TEAMS | One connected game





---

### Slide 2

* **Header:** THE STORY
* **Title:** From the problem to the product.
* **Subtitle:** Five chapters: context, research, design, delivery and learning.
* **Agenda Items:**
* **01 CONTEXT (Background):** Organisation, problem, objectives.
* **02 THE GAP (Research):** Research papers and apps.
* **03 THE PLAN (Design):** Modules, stack, architecture, flows.
* **04 THE BUILD (Work done):** Features, contributions, challenges.
* **05 THE TAKEAWAY (Closing):** Outcomes, future work, references.


* **Through line:** Fragmented sports, one connected platform.
* **Footer:** AGENDA A five-part story



---

### Slide 3

* **Header:** INTERNSHIP OVERVIEW
* **Title:** Built together. Shipped with purpose.
* **Subtitle:** Two months on Kridaz.
* **Sections:**
* **01 SAAVIK Solutions:** Sports platform | Supervisor: Bhargava Valaboju Raj
* **02 Three interns:** Frontend and mobile | One-week sprints
* **03 Skills in practice:** Monorepo, React, REST, Socket.io, Payments, Git | Focus: React, service integration, product workflow.


* **Graphic Labels:** VENUE DISCOVERY — Grounds & slots (Filter. Discover. Book.) | SPORT | RATING | FILTER | SAAVIK SOLUTIONS KRIDAZ | MAY-JUL-2026



---

### Slide 4: Problem statement

| Problem | What happens today | Effect |
| --- | --- | --- |
| Fragmented slot booking | Players call venues one by one; owners use notebooks or chats | Two groups may be promised the same slot |
| Unverified officials and coaches | No easy way to check qualifications; reputation spreads by word of mouth | Players hire without proof |
| Manual money tracking | Captains chase members; refunds tracked by hand | No single view of who owes what |
| Disconnected communities | Partners are found through scattered social groups | Skilled players and open slots rarely meet |

---

### Slide 5: Objectives

| Objective | How success is judged |
| --- | --- |
| Allow online slot booking | Live slot calendar, policy shown, pay to confirm |
| Prevent double booking | One slot can be confirmed only once |
| List only verified professionals | KYC approval before directory listing |
| Keep money traceable | Every credit, debit and refund in a ledger |
| Connect players | Teams, open games, messaging, leaderboard |
| Work on web and Android | One React codebase for both |

---

### Slide 6: Literature survey: research papers

| Study | What it offers | Technology | Gap |
| --- | --- | --- | --- |
| [1] Chatterjee et al., 2025 | Real-time slots, calendar scheduling, payments, owner and admin tools | HTML, CSS, Spring Boot, MySQL | Mobile app is future work; evaluation mostly qualitative |
| [2] Talath et al., 2025 | Separate user, ground owner and admin modules; owner approval | HTML, CSS, Java, MySQL | No payments or notifications; no measured results |
| [3] Kamble, 2024 | Registration, venue booking, adding grounds and courts | React, Spring Boot, MySQL | Little testing detail |
| [4] Ardiansyah et al. | Booking design with online payment, history and security measures | Web client-server design | Not implemented or user tested |

---

### Slide 7: Literature survey: existing apps

| Feature | Playo [5] | Hudle [6] | Kridaz design |
| --- | --- | --- | --- |
| Venue booking | Listed | Listed | Yes |
| Finding players | Listed | Listed | Yes |
| Coaches or trainers | Listed | Not seen | Yes, after KYC |
| Split payment | Not seen | Listed | Planned automation |
| Skill rating | Not seen | Listed | Leaderboard |
| Verified match officials | Not seen | Not seen | Yes |
| Ball-by-ball cricket scoring | Not seen | Not seen | Yes |

* **Footnote:** Based on App Store listings only. 'Not seen' does not prove the app lacks the feature.



---

### Slide 8: Research gap

* **What is already solved:**
* Online slot booking
* Owner and admin management
* Finding nearby players


* **What is weak in the reviewed work:**
* No verification flow for match officials
* Match scoring not covered
* Limited testing evidence in the papers


* **What Kridaz combines:**
* KYC-verified professionals
* Live scoring and leaderboard
* Booking, wallet and community in one app





---

### Slide 9: Proposed solution by user

* **Players:** Search venues and book hourly slots; Host or join games; Manage team and wallet; Follow the community and leaderboard
* **Professionals:** Register as umpire or coach; Complete KYC; Score matches; View analytics dashboard
* **Venue owners:** Verify the venue; Publish hours and slots; Receive bookings and payouts; Track occupancy and earnings
* **Administrators:** Approve KYC; Moderate content; Oversee venue inventory



---

### Slide 10: Platform scope: 15 modules

| Module | Purpose | Module | Purpose |
| --- | --- | --- | --- |
| Home | Feed, upcoming games | My Team | Roster and invites |
| Venue Bookings | Discovery, slots, payment | My Bookings | History, cancellation |
| Community | Feed, reels, stories | My Hosted Games | Games the user hosts |
| Games | Browse and host | My Joined Games | Games the user joined |
| Players | Nearby discovery | Global Leaderboard | Player rankings |
| Profile | Avatar, status, stats | My Wallet | Credits and ledger |
| Messages | Real-time chat | Scoring | Ball-by-ball scoring |
| — | — | Role Dashboard | Professional and owner analytics |

---

### Slide 11: Technology stack

| Layer | Technology | Why it is used |
| --- | --- | --- |
| Frontend | React 18, Vite | Reusable components, fast builds |
| State and data | Redux Toolkit, RTK Query | Global state, API caching and refresh |
| Styling | Tailwind CSS | Mobile-first design |
| Backend | Node.js, Express.js, JWT, Zod | REST API, login and roles, validation |
| Database | PostgreSQL, Prisma | Relational data, typed queries |
| Cache and locks | Redis | Slot locks and caching |
| Real time | Socket.io | Messages and live scores |
| Mobile | Capacitor 8, Capgo | Android build and over-the-air updates |
| Services | Razorpay, Cloudflare R2 | Payments; media and documents |

---

### Slide 12: Approach: one-week Agile sprints

* **Cycle:** Sprint planning → Build with daily stand-ups → Weekly demo → Review and adjust
* **Timeline:**
* **May 1 to 15:** Codebase study, design tokens, setup, wireframes
* **May 16 to 31:** Pro Directory, HostGame, Community, Team popups, analytics dashboard
* **June 1 onwards:** API integration, KYC, scoring, wallet and owner screens


* **Workflow:** Git: personal branches, merged into version3 and main after review.



---

### Slide 13: System architecture

* **Clients:** React web app (role-based routes) | Capacitor Android app
* **State layer:** Redux Toolkit, RTK Query, Socket.io client
* **API Layer:** Express.js API: JWT role guards, Zod validation, REST, Socket.io rooms
* **Infrastructure & Services:** PostgreSQL + Prisma | Redis: locks, cache | Razorpay: payments | Cloudflare R2: files
* **Note:** Clients never access the database directly. Every request goes through the API.



---

### Slide 14: Database design: 10 main tables

| Table | Key fields | Relationship |
| --- | --- | --- |
| Users | name, phone, email, avatar | Central table |
| RoleProfiles | role, kycStatus, documents | Belongs to a user |
| Venues | sports, hours, price, policy | Owned by a user |
| SlotBookings | date, time, status, amount | Links user and venue |
| Teams | captain, name, sport | Led by a user |
| Games | host, slot, players needed | Uses a booking |
| MatchScores | innings, over, ball, runs | Belongs to a game |
| Wallet Transactions | type, amount, balance | Belongs to a user |
| ReelsStories, Messages | media, body, timestamps | Created by users |

---

### Slide 15: Slot booking sequence

* **Steps:** 1. Select venue, date, slot → 2. API locks slot in Redis (300 s) → 3. Booking saved as HELD → 4. Razorpay payment → 5. Webhook confirms payment → 6. Status CONFIRMED
* **Why a lock:** Two players may choose the same slot at once. Only one can hold it.
* **Final safeguard:** A unique database constraint stops a second confirmation.
* **Settlement:** The design holds funds and releases them to the owner after the match.



---

### Slide 16: Live scoring sequence

* **Steps:** 1. Scorer taps run or wicket → 2. Socket.io sends ball event → 3. Server validates → 4. Ball saved in database → 5. Score broadcast to match room → 6. Spectator screens update
* **Details:**
* Supports runs 0 to 6, wicket, wide, no-ball, bye, undo and end over
* Redis caches the live scoreboard
* Leaderboard totals update at the end of an innings





---

### Slide 17: Use cases by role

| Actor | Main use cases |
| --- | --- |
| Player | Book venues, host or join games, manage team and wallet, use community, search professionals, view scores |
| Sports professional | Register and complete KYC, score matches, view analytics dashboard |
| Venue owner | Complete KYC, manage venue and slots, view analytics |
| Platform admin | Approve KYC, moderate the platform, oversee venues |

---

### Slide 18: Screens: booking and wallet

* **Screens Shown:**
* **Venue listing:** Green Arena Turf (Gachibowli, ₹1,200/hr, ★ 4.6), Striker's Ground (Madhapur, ₹900/hr, ★ 4.4), sport filters (All, Cricket, Football, Badminton).
* **Slot booking:** Date selector (Mon 8 - Fri 12), 60-min slot grid, "2 slots • Tue 9" (₹2,400), "Confirm & Pay securely".
* **Wallet ledger:** Available credits ₹1,850 (+Add money), Transactions (Refund Green Arena +₹600, Slot booking -₹2,400, Top-up via Razorpay +₹3,000, Game split Hawks -₹171).
* **Community feed:** Feed, Reels, Followers, Groups; posts by Arjun R. and Imran S.





---

### Slide 19: Screens: Pro Directory and registration

* **Screens Shown:**
* **Pro Directory:** "THE PRO DIRECTORY" (500+ Active Pros, 98% Success Rate), Available Experts (Marcus Chen, Elena Rodriguez, Sarah Jenkins, David Okoro), Professional Onboarding, Verified by Kridaz.
* **Filters:** Specialty (Coach, Umpire, Analyst, Nutrition), Minimum rating (4.0+, 4.5+, 5.0), Availability (This week, Remote only), "Show 24 experts".
* **KYC details and OTP (Step 1/3):** Role selection (Umpire, Coach, Venue Owner), Full name (Rahul Verma), Domain/sport (Cricket • Match officiating), Experience (6 years), Mobile number & OTP verification.
* **Approval and payout (Step 3/3):** Pending admin approval banner, Account holder, Bank account number, IFSC code, UPI ID (payout), "Submit for verification".





---

### Slide 20: Screens: dashboard and scoring

* **Umpire Analytics Dashboard (Last 30 days):**
* KPIs: Matches Officiated (42), Avg. Rating (4.7), Occupancy (78%), Earnings (₹36,400), Reviews (118).
* Charts: Matches trend, Occupancy trend, Money trend; Export Report button.


* **Scoring console:**
* Match: Falcons vs Titans (T20 • Live • Innings 1), Score: 128/3 (Overs 14.2, CRR 8.93).
* Players: Striker: A. Reddy 54*, Non-striker: K. Rao 21, Bowler: S. Ali 2/24.
* Ball-by-ball input buttons: 0, 1, 2, 3, 4, 6, W, Wd, Nb, Bye, Undo, End Over.





---

### Slide 21: My individual contribution: the booking journey

* **Subtitle:** Manognan | What I built for players and venue owners (4 MODULES)
* **Player Experience:**
* **01 FIND A VENUE:** I built venue discovery with sport filters, ratings and operating hours.
* **02 CHOOSE A SLOT:** I added available, booked and selected states with a live price summary.
* **03 CONFIRM BOOKING:** I connected slot selection to payment confirmation and My Bookings.
* **04 TRACK THE WALLET:** I built a credit ledger for top-ups, debits and refunds.


* **Venue-Owner Experience:**
* I built owner tools: Owner dashboard + slot-management interfaces
* **OPEN / BLOCK:** Control slot availability | **VIEW BOOKINGS:** See upcoming reservations | **TRACK OCCUPANCY:** Understand venue usage


* **Challenges I Addressed:** Real-time slot consistency; Clear refunds and partial payments; Owner tables on smaller screens.



---

### Slide 22: My contribution: what I owned, built and solved

* **Subtitle:** Manognan | Responsibilities, features implemented, challenges addressed
* **DISCOVERY + BOOKING:** Owned turf discovery and ground-booking screens → Sport filters, ratings and hours → interactive slot states + live price → payment confirmation + My Bookings → Handled availability consistency when others book at the same time.
* **WALLET + LEDGER:** Owned the wallet and credit-ledger interface → Top-ups, debits and refunds shown as clear wallet transactions → Made refunds and partial payments easier to understand.
* **VENUE-OWNER TOOLS:** Owned the owner dashboard and slot management → Open / block slots, view bookings and track occupancy → Designed owner tables to work on smaller screens.
* **Scope:** 4 of 15 modules (Venue Bookings, My Bookings, My Wallet, Venue-owner Dashboard). Integrated RTK Query endpoints for venues, slots, bookings and wallet transactions. Evidence: commits dated May 30-June 2, 2026.



---

### Slide 23: How my modules fit the tech stack

* **Subtitle:** Kridaz platform architecture | My contribution: web UI + venue, booking and wallet API integration
* **Request and Data Flow:**
* **1 UI:** React 18 + Vite, Tailwind CSS (Discovery, slots, wallet, owner dashboard)
* **2 STATE + API:** Redux Toolkit, RTK Query (Endpoints for venues, slots, bookings and wallet transactions)
* **3 SERVICE:** Express.js REST API, JWT + Zod (Authenticated requests and validated inputs)
* **4 DATA + LOCKS:** PostgreSQL + Prisma, Redis (Relational records, slot locks and caching)


* **What This Meant For My Work:** Build the experience; let the API own shared data. My screens used RTK Query endpoints for venue discovery, slot availability, bookings and wallet transactions. Shared server state could be cached and refreshed; Redis provided platform-level slot locking and caching.
* **Scope:** 4 of 15 modules (Venue Bookings, My Bookings, My Wallet, Venue-owner Dashboard).



---

### Slide 24: How I tackled the tricky parts

* **AVAILABILITY RACE:** Two users may try the same slot → Show slot states → submit booking through API → server-side Redis slot lock protects shared availability → refresh the slot data → Result: Fewer stale choices; booking status stays consistent.
* **UNCLEAR WALLET ENTRIES:** Refunds and partial payments can be confusing → Keep top-ups, debits and refunds distinct in the credit ledger; make the transaction amount and type easy to scan → Result: Players can follow where credits went.
* **DENSE OWNER TABLES:** Venue operations need many controls and booking details → Group the owner tasks around open / block slots, bookings and occupancy; keep the dashboard usable on smaller screens → Result: Owners can find common actions more easily.
* **Summary:** A simple explanation: make availability trustworthy, money movements understandable, and owner actions easy to reach.



---

### Slide 25: Individual contribution: Abhiram Karthik Bhaskara

* **Focus:** Frontend and mobile-web development across directory, analytics, booking and community experiences
* **Primary Responsibilities:**
* Modernised the Professionals (Pro Directory) page with responsive filters and refined typography.
* Redesigned Coach Performance Overview into the Umpire Analytics Dashboard.
* Refined HostGame and Ground Booking flows for mobile.
* Delivered a mobile-responsive Community page and Team management popups.
* Updated profile avatar status UI and migrated personal-branch changes into the version3 feature-directory structure.


* **Key Deliveries:** Pro Directory (hero, filters, sorting, verified cards); Umpire Analytics (KPI cards, trend charts, match history, ratings breakdown); HostGame and Ground Booking mobile flows; Community and Team responsive feed/popups; Profile avatar status update and version3 migration.
* **Evidence:** 8 verified commits (May 16 - June 1, 2026) | Branches: abhiram, version3 and main.



---

### Slide 26: Feature delivery: Pro Directory & analytics

* **Subtitle:** Frontend improvements documented in Abhiram's internship report Section 5.2 and 5.4
* **PRO DIRECTORY:** Hero statistics and professional search; Verified expert cards with specialty, credentials, location and starting rate; Specialty, minimum-rating and availability filters; sort by rating; Mobile filters presented through a bottom sheet.
* **UMPIRE ANALYTICS DASHBOARD:** Five KPI cards (matches, rating, occupancy, earnings and reviews); Trend charts, recent match history, ratings breakdown and Export Report.
* **Screenshots Shown:** Umpire Analytics Dashboard (Fig. 5.12), Match history and ratings breakdown (Fig. 5.13), Professional Coaches page "BUILD YOUR LEGACY." call-to-action and benefit cards (Manage Roster, Attract Athletes, Host Masterclasses).



---

### Slide 27: Mobile experience: Community, Team & profile UI

* **Subtitle:** Responsive frontend work across social, team-management and profile experiences
* **DELIVERED FEATURES:**
* Community feed redesign with reels, stories, followers, groups, likes, comments and sharing
* Mobile-responsive Team popup with captain badge, roster, roles and player search/invite
* Profile avatar status UI update
* HostGame and Ground Booking flow refinements for mobile


* **CHALLENGES ADDRESSED:**
* Kept dense professional cards, analytics tables and popups readable and tappable on phones
* Migrated personal-branch changes into version3 feature directories without losing history


* **Screenshots:** Team invite popup, Wallet ledger, Community feed (Fig. 5.14-5.16).



---

### Slide 28: Abhiram's GitHub contribution trail

| Date | Commit | Recorded Change |
| --- | --- | --- |
| May 16 | 881c9b6 | Pro Directory modernization |
| May 18 | ce8f379 | HostGame & booking mobile refinements |
| May 19 | 03381a4 | Community and Team popup redesign |
| May 19 | d1dc2b2 | Migration into version3 feature directories |
| May 28 | 512338b | Umpire Analytics Dashboard redesign |
| May 28 | ca11cb6 | Professional overview request UI |
| May 30 | b672bd3 | Profile avatar status UI |
| Jun 1 | 539a014 | Pro Directory layout refinement |

* **Feature Areas:** Pro Directory, HostGame and Ground Booking, Community and Team, Umpire Analytics, Profile, Code organisation.
* **Summary:** 8 commits across 6 distinct days (May 16 - June 1, 2026) across branches main, version3 and abhiram.



---

### Slide 29: Individual contribution: Jay Shreeram Yeraballi

* **Focus:** Role onboarding, live scoring and client-server integration
* **Responsibilities:** Build multi-role KYC registration and verification workflows; Build ball-by-ball cricket scoring and Global Leaderboard interfaces; Integrate the client with API and real-time services; Own Android build and device QA.
* **Key Implementations:**
* Three-step onboarding: personal details with mobile OTP, document upload, then admin approval and payout setup.
* Role-specific document sets for Umpire, Coach and Venue Owner (NIS / BCCI / AIFF, GST and property documents).
* Ball-by-ball scoring interface and Global Leaderboard UI.
* Socket.io live updates using rooms per match.
* RTK Query endpoints and cache tags, Socket.io client wiring, and Capacitor 8 Android build.


* **Challenges Addressed:** Building one onboarding wizard that adapts to three roles without maintaining three separate flows; Keeping scoreboard state consistent for the scorer and spectators when messages arrive out of order; Debugging behaviour differences between browser and Android WebView.
* **Scope:** Scoring, Global Leaderboard, KYC onboarding, Integration across all 15 modules.



---

### Slide 30: Individual contribution: Multi-role KYC onboarding

* **Subtitle:** Primary implementation area — One role-adaptive registration flow for three professional categories (3 ROLES, 3 STEPS)
* **01 DETAILS & OTP:** Select role (Umpire, Coach or Venue Owner); Capture personal and domain details; Verify mobile number using OTP.
* **02 DOCUMENTS:** Upload role-specific documents; Government ID for all roles; Professional certificates / venue documents as applicable.
* **03 APPROVAL & PAYOUT:** Show admin-review status; Collect bank, IFSC and UPI details; Support approval and payout onboarding.
* **Implementation challenge:** Designing one reusable wizard that adapts fields and document requirements to three roles instead of maintaining three separate onboarding flows.



---

### Slide 31: Individual contribution: Live scoring & platform integration

* **BALL-BY-BALL SCORING:** Scoring interface for runs, wickets and extras; Global Leaderboard UI; Live score updates through Socket.io rooms per match.
* **CLIENT-SERVER INTEGRATION:** RTK Query endpoints for server data and mutations; Socket.io client wiring for real-time updates; Integration work spanning the platform's 15 modules.
* **REAL-TIME SCORING FLOW:** SCORER UI (Run / wicket / extra) → SOCKET.IO (Ball event) → SERVER (Validate & persist) → MATCH ROOM (Broadcast update) → SPECTATORS (Updated scoreboard).
* **Mobile delivery:** Capacitor 8 Android build and device QA. Challenges included maintaining scoreboard consistency when events arrive out of order and debugging browser vs Android WebView differences.



---

### Slide 32: UI improvements, collaboration & testing evidence

* **Subtitle:** Documented team activity from May 19-28, 2026
* **MY SHARED UI & QA WORK:**
* Updated colours and UI elements across pages
* Refined typography, Scorer and Pros icons, and card gradients
* Created page-specific pop-ups
* Collaborated with Abhiram on dashboard improvements
* Contributed to visual refinement of the Professionals dashboard
* Tested the venue page, documented bugs and shared the report


* **Evidence Figures:** Fig. 7.7 (19 May 2026: UI colour updates & pop-ups), Fig. 7.8 (23 May 2026: Collaboration with Abhiram on dashboard improvements), Fig. 7.9 (25-28 May 2026: Venue-page testing, issue identification and reporting), Fig. 7.10 (26 May 2026: Joint development and visual refinement of the Professionals dashboard).



---

### Slide 33: GitHub contribution trail

* **Subtitle:** Verified commits recorded under GitHub user 8jayram4 | main branch | May 22-28, 2026
| Commit | Date | Recorded change |
| :--- | :--- | :--- |
| 1a0a17b | May 22 | Updated colours and typography |
| b71ad26 | May 28 | Updated UI elements, icons and theme colours |
| 1927390 | May 28 | Updated Scorer icon |
| f326108 | May 28 | Reverted Scorer icon; retained Pros icon update |
| eb69d89 | May 28 | Updated Scorer and Pros cards, gradients and icons |
* **Notes:** Source: Internship Report, Section 7.3, pages 19-19A. Merge commits also recorded on May 26-28 while syncing main and version3 into the Jay-Shreeram branch.



---

### Slide 34: Backend architecture and implemented features

* **Subtitle:** A REST API supported by WebSocket, notification and background-worker services
* **Architecture Flow:**
* **WEB & ANDROID CLIENTS** (Players • Professionals • Owners) → *HTTPS / events* → **API + REAL-TIME GATEWAY** (REST controllers • WebSocket) → *validated calls* → **DOMAIN MODULES** (Identity • Venues • Bookings) → *persist / cache* → **DATA & STORAGE** (DB • Redis • S3)
* Async/Events from Domain Modules → **NOTIFICATION SERVICE** (API • consumers • dispatch) & **BACKGROUND WORKERS** (Outbox • scheduled jobs) → *publish* → **MESSAGE BROKER** (RabbitMQ • retries • DLQ)


* **How it fits together:** Client requests enter through the REST API, where input is validated and authentication and role checks are applied before domain logic runs. WebSocket modules deliver supported live updates. Notifications and background workers handle asynchronous work outside the request-response path.
* **Architecture note:** Service-oriented application architecture; domain modules share the backend runtime and supporting infrastructure.



---

### Slide 35: Backend feature domains and shared capabilities

* **Core Backend Modules:**
* **IDENTITY & PLATFORM GOVERNANCE:** Authentication, authorization and user profiles; Venue-owner identity, onboarding and verification; Role/capability checks, admin governance, elevation and runtime kill switches.
* **VENUES, AVAILABILITY & COMMERCE:** Venue onboarding, facility/court catalogue and media handling; Slot inventory, rolling slot generation, booking lifecycle and waitlists; Base and dynamic pricing / surge processing; Payment callbacks, wallets, payouts, settlement and double-entry ledger.
* **COMMUNITY & SPORTS:** Discovery, hosted games, matchmaking, teams and social connections; Posts, reviews, reputation, ratings, live feeds and scoring; Tournaments, academy-related modules and professional marketplace APIs for coaches, umpires and scorers.


* **Shared Platform Capabilities:** Request validation, structured and audit logging, rate limiting, idempotency for mutations, feature flags, caching, security middleware, API documentation, health/readiness probes, Prometheus and OpenTelemetry observability.



---

### Slide 36: Booking, payment and financial processing

* **Lifecycle:** 1 SEARCH (Browse venues and courts) → 2 AVAILABILITY (Read slot inventory) → 3 HOLD / BOOK (Validate slot and create booking) → 4 PAYMENT (Process payment and callback) → 5 LEDGER (Record debit / credit entries) → 6 SETTLEMENT (Payout and reconciliation)
* **PROTECTION & CONSISTENCY:** Idempotency helps prevent duplicate mutation effects. Slot inventory and booking logic work together to reduce conflicting reservations. Payment callbacks/webhooks update payment state.
* **FINANCIAL CONTROL:** The double-entry ledger records balanced financial movements. Wallets, payouts and settlement are supported by scheduled reconciliation and integrity jobs.
* **Note:** The slot engine is shared by booking and pricing, so the availability decision and price presented to the user are connected to the same booking workflow.



---

### Slide 37: Verification, notifications and event processing

* **Verification Flow:** User / venue owner submits details → Validation + role checks → Verification workflow → Approved / rejected status recorded
* **Operations Flow:** Domain action booking / payment → Outbox event written → RabbitMQ publish + confirm → Consumer → dispatch → notification provider
* **Reliability controls:** Retries, publisher confirms, dead-letter handling and graceful shutdown help protect event delivery. Scheduled workers also support reconciliation and integrity checks. The notification service separates API, consumer, dispatch and provider responsibilities.
* **Real-time scope:** Documented WebSocket functionality includes booking-status updates and live notifications. Chat is described as potential in the WebSocket README, so it is not presented here as a confirmed implemented feature.



---

### Slide 38: Challenges and design approach

| Challenge | Approach |
| --- | --- |
| Two payments for the same slot | Redis lock, transaction and unique constraint |
| Desktop-first screens broke on phones | Mobile-first layouts, bottom sheets, larger touch targets |
| Client and server data mismatch | Shared Zod schemas and constants |
| Moving work to a new folder structure | Dedicated migration commit that kept history |
| Merge conflicts among three interns | Module ownership, small commits, stand-ups |
| New stack and changing priorities | Weekly planning and early demos |

---

### Slide 39: Outcomes and learning

* **Project scope:**
* 15 modules
* 4 user types
* 3 KYC roles with 3 steps each
* 10 database tables documented


* **Technical learning:**
* Responsive design
* State and API handling
* Real-time and payment concepts
* Monorepo structure


* **Team learning:**
* Agile sprints
* Git branching and merging
* Bug reporting
* Demos and feedback





---

### Slide 40: Future work

* **Split payments:** Collect each team member's share automatically when a slot is booked.
* **Matchmaking:** Suggest players and officials based on skill, location and availability.
* **Tournaments:** Add fixtures, standings and performance trends over a season.
* **Currencies:** Show prices and wallet balances in INR, USD and EUR.