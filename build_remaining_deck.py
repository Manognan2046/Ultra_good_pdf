from __future__ import annotations

import html
import re
from pathlib import Path

from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter


ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content.md"
FIRST_THREE = ROOT / "ppt_first_3_pages.pdf"
STATES = ROOT / ".deck_states"
OUTPUT = ROOT / "ppt_completed.pdf"

LEADS = {
    4: "Players, professionals and venue owners relied on disconnected tools.",
    5: "Goals that guide the product design.",
    6: "Four studies shaped the platform requirements.",
    7: "A feature snapshot across Playo, Hudle and the Kridaz design.",
    8: "The opportunity is in connecting the complete sports loop.",
    9: "Each role gets a focused workflow, with shared data behind it.",
    10: "Fifteen modules grouped around the jobs users need to complete.",
    11: "A typed web stack connects reusable screens to durable data.",
    12: "Plan small, demonstrate early, then adjust with feedback.",
    13: "Web and Android share contracts; services own persistence and side effects.",
    14: "Core platform relationships connect users to activity.",
    15: "Six steps move a slot from selection to settlement.",
    16: "Validate, store and broadcast each ball to the match room.",
    17: "Four role journeys share a platform without sharing every control.",
    18: "Discovery leads straight into venue booking and payment.",
    19: "Directory search and verification share one responsive path.",
    20: "Dashboards support both match operations and platform oversight.",
    21: "My work connected venue discovery to payment and owner operations.",
    22: "Owned screens became clear booking, wallet and owner workflows.",
    23: "Shared server data powers discovery, booking and wallet screens.",
    24: "Trust and usability shaped three practical design decisions.",
    25: "Responsive delivery across discovery, analytics and community.",
    26: "Filters, verified cards and performance indicators make search useful.",
    27: "Community and team tools bring social activity into reach on phones.",
    28: "Eight commits document iterative delivery across feature areas.",
    29: "Role onboarding and live scoring helped make the platform operational.",
    30: "One role-adaptive wizard supports umpire, coach and venue-owner onboarding.",
    31: "Scorer UI, server mutation and match-room broadcast stay connected.",
    32: "Shared UI work improved colour, typography, icons and page-specific popups.",
    33: "Verified commits document the visual refinement trail.",
    34: "Requests, domain modules, storage and async work have explicit boundaries.",
    35: "Shared capabilities support identity, commerce, community and operations.",
    36: "Availability, payment and ledger move together from search to payout.",
    37: "Async events keep verification and booking workflows responsive.",
    38: "Pair recurring risks with explicit engineering guardrails.",
    39: "Product scope, technical learning and teamwork grew together.",
    40: "Four roadmap ideas extend payments, competition and discovery.",
}

TABLE_PAGES = {4, 5, 6, 7, 10, 11, 14, 17, 28, 33, 38}
FLOW_PAGES = {12, 15, 16, 30, 31, 36, 37}
ARCH_PAGES = {13, 34}
IMAGE_PAGES = {
    18: [
        ("ui-000.png", "Venue discovery"),
        ("ui-001.png", "Slot picker"),
        ("ui-002.png", "Wallet ledger"),
        ("ui-003.png", "Community feed"),
    ],
    19: [
        ("ui-004.png", "Pro Directory"),
        ("ui-005.png", "Search filters"),
        ("ui-006.png", "Details and OTP"),
        ("ui-007.png", "Approval and payout"),
    ],
    20: [("ui-008.png", "Umpire analytics"), ("ui-009.png", "Scoring console")],
    26: [
        ("evidence-000.png", "Analytics implementation"),
        ("evidence-001.png", "Professional directory"),
    ],
    27: [("evidence-002.png", "Community, team and profile UI")],
    32: [
        ("collaboration-000.png", "UI and collaboration evidence"),
        ("collaboration-001.png", "Reviewed implementation activity"),
        ("collaboration-002.png", "Merged work on main"),
    ],
}

SPECIAL_ARCH = {
    13: [
        ("Clients", "React role-based web and Capacitor Android."),
        ("State", "Redux Toolkit, RTK Query and Socket.io client."),
        ("Gateway", "Express REST, JWT guards, Zod validation and rooms."),
        ("Services", "PostgreSQL, Redis, Razorpay and Cloudflare R2."),
    ],
    34: [
        ("Clients", "Web and Android send HTTPS requests and events."),
        ("Gateway", "REST controllers and WebSocket connections."),
        ("Domains", "Identity, venues, bookings, games and community."),
        ("Services", "Notifications, workers, database, Redis and object storage."),
    ],
}


def inline(value: str) -> str:
    escaped = html.escape(value.strip(), quote=True)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escaped)


def parse_slides() -> list[dict]:
    source = CONTENT.read_text(encoding="utf-8")
    sections: list[tuple[int, str, list[str]]] = []
    current: tuple[int, str, list[str]] | None = None
    for line in source.splitlines():
        if line.startswith("### Slide "):
            heading, separator, title = line.partition(":")
            parts = heading.split()
            if separator and len(parts) == 3 and parts[2].isdigit():
                if current is not None:
                    sections.append(current)
                current = (int(parts[2]), title.strip(), [])
                continue
        if current is not None:
            current[2].append(line)
    if current is not None:
        sections.append(current)

    slides = []
    for page, title, lines in sections:
        tables: list[list[list[str]]] = []
        items: list[tuple[str, str]] = []
        table_rows: list[list[str]] = []
        for line in lines + [""]:
            stripped = line.strip()
            if stripped.startswith("|"):
                cells = [cell.strip() for cell in stripped.strip("|").split("|")]
                if not all(re.fullmatch(r"[:\- ]+", cell or " ") for cell in cells):
                    table_rows.append(cells)
                continue
            if table_rows:
                tables.append(table_rows)
                table_rows = []
            bullet = re.match(r"^\s*\*\s+(.*)$", line)
            if not bullet:
                continue
            value = bullet.group(1).strip()
            if value.startswith("**") and "**" in value[2:]:
                label, body = value[2:].split("**", 1)
                items.append((label.rstrip(":").strip(), body.lstrip(": ").strip()))
            elif value:
                items.append(("", value))
        subtitle = next((body for label, body in items if label.lower() == "subtitle"), "")
        slides.append(
            {
                "page": page,
                "title": title,
                "lead": subtitle or LEADS.get(page, "Kridaz platform design and delivery."),
                "items": [
                    (label, body)
                    for label, body in items
                    if label.lower() not in {"subtitle", "screenshots", "screenshots shown"}
                ],
                "tables": tables,
            }
        )
    slides = [slide for slide in slides if 4 <= slide["page"] <= 40]
    if [slide["page"] for slide in slides] != list(range(4, 41)):
        raise RuntimeError("content.md must contain slides 4 through 40 in order")
    return slides


def compact(value: str, limit: int = 27) -> str:
    words = value.split()
    if len(words) <= limit:
        return value
    return " ".join(words[:limit]).rstrip(" ,;:") + "..."


def note_for(slide: dict) -> str:
    for label, body in slide["items"]:
        if label.lower() in {"note", "notes", "summary", "scope", "footnote", "architecture note"}:
            return compact(body, 25)
    return "One connected journey: discover, book, play and learn."


def cards(slide: dict) -> str:
    excluded = {"note", "notes", "summary", "scope", "evidence", "footnote", "subtitle"}
    items = [(label, body) for label, body in slide["items"] if label.lower() not in excluded]
    if not items and slide["tables"]:
        items = [(row[0], " · ".join(row[1:])) for row in slide["tables"][0][1:]]
    items = items[:8]
    if not items:
        items = [("In focus", slide["lead"])]
    return '<div class="card-grid count-%d">%s</div>' % (
        len(items),
        "".join(
            '<article class="card"><span class="card-index">%02d</span><h3>%s</h3><p>%s</p></article>'
            % (index, inline(label or f"Detail {index}"), inline(compact(body)))
            for index, (label, body) in enumerate(items, 1)
        ),
    )


def table(slide: dict) -> str:
    rows = slide["tables"][0] if slide["tables"] else []
    if not rows:
        return cards(slide)
    header, *body = rows
    body = body[:10]
    return (
        '<div class="table-wrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
        % (
            "".join(f"<th>{inline(cell)}</th>" for cell in header),
            "".join(
                "<tr>%s</tr>" % "".join(f"<td>{inline(compact(cell, 24))}</td>" for cell in row)
                for row in body
            ),
        )
    )


def sequence(slide: dict) -> str:
    if slide["page"] == 12:
        steps = [
            ("01", "May 1–15", "Codebase study, design tokens, setup and wireframes."),
            ("02", "May 16–31", "Directory, HostGame, Community, Team and analytics."),
            ("03", "June onward", "API integration, KYC, scoring, wallet and owner screens."),
        ]
    elif slide["page"] in {13, 34}:
        steps = [(f"{index:02d}", title, body) for index, (title, body) in enumerate(SPECIAL_ARCH[slide["page"]], 1)]
    elif slide["page"] == 15:
        steps = [
            ("01", "Select", "Choose venue, date and slot."),
            ("02", "Lock", "Hold availability in Redis for 300 seconds."),
            ("03", "Hold", "Create a pending booking."),
            ("04", "Pay", "Complete the Razorpay checkout."),
            ("05", "Verify", "Webhook validates the payment."),
            ("06", "Confirm", "Set the booking to confirmed."),
        ]
    elif slide["page"] == 16:
        steps = [
            ("01", "Input", "Scorer records a run, wicket or extra."),
            ("02", "Validate", "Server checks the scoring event."),
            ("03", "Save", "Persist the ball and update totals."),
            ("04", "Broadcast", "Publish to the Socket.io match room."),
            ("05", "Refresh", "Spectator scoreboards update."),
        ]
    elif slide["page"] == 30:
        steps = [
            ("01", "Details + OTP", "Choose role, add profile details and verify mobile."),
            ("02", "Documents", "Upload government ID and role-specific proof."),
            ("03", "Review + payout", "Show admin status and collect payout details."),
        ]
    elif slide["page"] == 31:
        steps = [
            ("01", "Capture", "Record a run, wicket or extra."),
            ("02", "Mutate", "RTK Query sends the scoring action."),
            ("03", "Validate", "Server checks event and score state."),
            ("04", "Persist", "Save the ball and update totals."),
            ("05", "Broadcast", "Socket.io updates the match room."),
            ("06", "Consume", "Spectators and leaderboard refresh."),
        ]
    elif slide["page"] == 36:
        steps = [
            ("01", "Search", "Browse venues and slot inventory."),
            ("02", "Check", "Validate availability and policy."),
            ("03", "Hold", "Lock slot and create pending booking."),
            ("04", "Pay", "Process payment and verify callback."),
            ("05", "Ledger", "Record debit, credit or refund."),
            ("06", "Settle", "Release owner payout after the match."),
        ]
    else:
        steps = [
            ("01", "Submit", "Send user or venue details."),
            ("02", "Validate", "Check role and required fields."),
            ("03", "Review", "Record the verification decision."),
            ("04", "Publish", "Write an outbox event."),
            ("05", "Queue", "Route work through RabbitMQ."),
            ("06", "Notify", "Dispatch a status or booking update."),
        ]
    return '<div class="flow-grid count-%d">%s</div>' % (
        len(steps),
        "".join(
            '<article class="flow-step"><span>%s</span><h3>%s</h3><p>%s</p></article>'
            % (number, inline(title), inline(body))
            for number, title, body in steps
        ),
    )


def image_grid(page: int) -> str:
    images = IMAGE_PAGES[page]
    return '<div class="image-grid count-%d">%s</div>' % (
        len(images),
        "".join(
            '<figure><img src="deck_assets/%s" alt="%s"><figcaption>%s</figcaption></figure>'
            % (html.escape(filename), html.escape(label), html.escape(label))
            for filename, label in images
        ),
    )


def metrics(slide: dict) -> str:
    stats = ["15 modules", "4 user types", "3 KYC roles × 3 steps", "10 tables documented"]
    learning = [(label, body) for label, body in slide["items"] if label.lower() in {"technical learning", "team learning"}]
    return (
        '<div class="stat-grid">%s</div><div class="learning-grid">%s</div>'
        % (
            "".join(
                '<div class="stat"><b>%s</b><span>%s</span></div>'
                % (html.escape(value.split()[0]), html.escape(" ".join(value.split()[1:])))
                for value in stats
            ),
            "".join(
                '<article><h3>%s</h3><p>%s</p></article>'
                % (inline(label), inline(compact(body, 24)))
                for label, body in learning
            ),
        )
    )


def body(slide: dict) -> str:
    page = slide["page"]
    if page in IMAGE_PAGES:
        content = image_grid(page)
    elif page in TABLE_PAGES:
        content = table(slide)
    elif page in FLOW_PAGES or page in ARCH_PAGES:
        content = sequence(slide)
    elif page == 39:
        content = metrics(slide)
    else:
        content = cards(slide)
    return content


def surface(page: int) -> str:
    if page == 11:
        return "dark"
    if page in {5, 8, 13, 20, 29, 35, 40}:
        return "mint"
    if page in {7, 12, 16, 25, 31, 38}:
        return "blue"
    return "white"


def section(slide: dict) -> str:
    page = slide["page"]
    extra = "" if page in IMAGE_PAGES else f'<aside class="callout">{inline(note_for(slide))}</aside>'
    layout = "images" if page in IMAGE_PAGES else "table" if page in TABLE_PAGES else "flow" if page in FLOW_PAGES | ARCH_PAGES else "metrics" if page == 39 else "cards"
    return (
        f'<section class="slide {surface(page)} layout-{layout}" data-page="{page}">'
        f'<header><div class="eyebrow">KRIDAZ · INTERNSHIP PROJECT · {page:02d} / 40</div>'
        f'<h1>{inline(slide["title"])}</h1><p class="lead">{inline(slide["lead"])}</p></header>'
        f'<main>{body(slide)}</main>{extra}'
        f'<footer><span>SAAVIK SOLUTIONS · SUMMER 2026</span><b>{page:02d}</b></footer></section>'
    )


CSS = r"""
<style>
*{box-sizing:border-box}html,body{margin:0;padding:0}body{font-family:"Plus Jakarta Sans","DejaVu Sans",sans-serif;background:#e8eee9;color:#14251f}
.slide{width:1280px;height:720px;overflow:hidden;position:relative;padding:44px 56px 30px;background:#fff;display:flex;flex-direction:column;page-break-after:always}
.slide:before{content:"";position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 100% 0,rgba(197,243,106,.10),transparent 30%)}
.slide>*{position:relative;z-index:1}.slide.mint{background:#f2f8f3}.slide.blue{background:#f2f6fc}.slide.dark{background:#10241b;color:#f8fafc}.slide.dark:before{background:radial-gradient(ellipse at 100% 0,rgba(197,243,106,.12),transparent 36%)}
header{margin-bottom:20px;flex:none}.eyebrow{font-size:11px;font-weight:800;letter-spacing:.1em;color:#147a50;margin-bottom:10px;text-transform:uppercase}.eyebrow:before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:#e5a33b;margin:0 9px 1px 0}
h1{font-size:36px;line-height:1.08;letter-spacing:-.03em;margin:0;color:#14251f;font-weight:800;max-width:1120px}.lead{font-size:16px;line-height:1.4;color:#52635d;margin:9px 0 0;max-width:1020px}.dark h1{color:#f8fafc}.dark .lead{color:#b5c6bb}.dark .eyebrow{color:#c5f36a}
main{display:flex;flex:1;min-height:0;flex-direction:column}.card-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:13px;flex:1;min-height:0;align-content:stretch;grid-auto-rows:minmax(0,1fr)}
.card-grid.count-4,.card-grid.count-8{grid-template-columns:repeat(4,minmax(0,1fr))}.card-grid.count-2{grid-template-columns:repeat(2,minmax(0,1fr))}.card-grid.count-5,.card-grid.count-6,.card-grid.count-7{grid-template-columns:repeat(3,minmax(0,1fr))}
.card{--accent:#147a50;border:1px solid #dce5df;border-top:3px solid var(--accent);border-radius:12px;padding:16px 17px;background:#fff;display:flex;flex-direction:column;justify-content:center;min-height:0;box-shadow:0 8px 20px #183a2508}
.card:nth-child(4n+2){--accent:#2563eb}.card:nth-child(4n+3){--accent:#e5a33b}.card:nth-child(4n){--accent:#e86e5b}.card-index{font-variant-numeric:tabular-nums;color:var(--accent);font-size:11px;font-weight:800;margin-bottom:13px}.card h3{font-size:16px;line-height:1.25;margin:0 0 7px}.card p{font-size:13px;line-height:1.43;color:#52635d;margin:0}
.table-wrap{flex:1;min-height:0;border:1px solid #dce5df;border-radius:12px;overflow:hidden;background:#fff}table{width:100%;height:100%;border-collapse:collapse;font-size:12px;line-height:1.32}th{text-align:left;background:#e8f2e9;color:#0b4e37;font-size:10px;letter-spacing:.06em;text-transform:uppercase;padding:10px 12px}td{padding:8px 12px;border-top:1px solid #e8eee9;color:#33463b;vertical-align:middle}tbody tr:nth-child(even){background:#f8faf8}td:first-child{font-weight:700;color:#14251f}
.flow-grid{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:10px;align-items:stretch;flex:1;min-height:0}.flow-step{--accent:#147a50;position:relative;display:flex;flex-direction:column;justify-content:center;padding:16px 14px;border:1px solid #dce5df;border-top:3px solid var(--accent);border-radius:12px;background:#fff}.flow-step:nth-child(4n+2){--accent:#2563eb}.flow-step:nth-child(4n+3){--accent:#e5a33b}.flow-step:nth-child(4n){--accent:#e86e5b}.flow-step span{font-size:11px;font-weight:800;color:var(--accent);margin-bottom:24px}.flow-step h3{font-size:15px;line-height:1.25;margin:0 0 7px}.flow-step p{font-size:12px;line-height:1.42;color:#52635d;margin:0}.flow-step:not(:last-child):after{content:"";position:absolute;width:10px;height:2px;right:-10px;top:34px;background:#2563eb;z-index:2}
.layout-images main{justify-content:center}.image-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:13px;flex:1;min-height:0;align-items:stretch}.image-grid.count-2{grid-template-columns:repeat(2,minmax(0,1fr))}.image-grid.count-1{grid-template-columns:1fr}.image-grid figure{margin:0;padding:10px;border:1px solid #dce5df;border-radius:12px;background:#f7faf8;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:0;overflow:hidden}.image-grid img{max-width:100%;max-height:430px;width:auto;height:auto;object-fit:contain;border-radius:6px;box-shadow:0 6px 16px #11251920}.image-grid.count-4 img{max-height:410px}.image-grid.count-2 img{max-height:425px;max-width:96%}.image-grid.count-1 img{max-height:435px;max-width:75%}figcaption{margin-top:8px;font-size:11px;font-weight:700;color:#147a50;text-align:center}
.callout{margin-top:13px;padding:10px 14px;border-left:4px solid #147a50;background:#eff7ee;color:#315543;font-size:12px;line-height:1.35;flex:none}.blue .callout{border-color:#2563eb;background:#eaf1ff;color:#324967}.dark .callout{border-color:#c5f36a;background:#1b3c2b;color:#dceee0}
.layout-flow .callout,.layout-table .callout,.layout-cards .callout{max-height:44px;overflow:hidden}.slide footer{position:relative;left:auto;right:auto;bottom:auto;margin-top:12px;border-top:1px solid #dce5df;padding-top:8px;display:flex;justify-content:space-between;color:#697770;font-size:9px;letter-spacing:.05em;flex:none}.dark footer{border-color:#315a47;color:#b5c6bb}.slide footer b{font-variant-numeric:tabular-nums}
.layout-metrics main{gap:16px}.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}.stat{padding:13px 15px;border:1px solid #dce5df;border-radius:10px;background:#fff;display:flex;align-items:center;gap:12px}.stat b{font-size:30px;color:#147a50}.stat span{font-size:12px;color:#52635d;font-weight:700}.learning-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:13px;flex:1}.learning-grid article{padding:20px;border:1px solid #dce5df;border-radius:10px;background:#fff}.learning-grid h3{font-size:18px;margin:0 0 10px}.learning-grid p{font-size:14px;line-height:1.5;color:#52635d;margin:0}
@media print{@page{size:1280px 720px;margin:0}html,body{width:1280px;margin:0;background:#fff}.slide{page-break-after:always;break-after:page;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
</style>
"""


def document(slides: list[dict]) -> str:
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=1280, initial-scale=1">'
        f'<base href="{ROOT.as_uri()}/"><title>Kridaz · Internship presentation</title>'
        + CSS
        + '</head><body>'
        + "".join(section(slide) for slide in slides)
        + "</body></html>"
    )


def render_pdf(html_path: Path, pdf_path: Path, browser) -> None:
    page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
    page.goto(html_path.as_uri(), wait_until="load")
    page.evaluate("document.fonts.ready")
    page.pdf(
        path=str(pdf_path),
        width="1280px",
        height="720px",
        print_background=True,
        prefer_css_page_size=True,
    )
    page.close()


def combine(output: Path, rest_pdfs: list[Path]) -> None:
    writer = PdfWriter()
    writer.append(str(FIRST_THREE))
    for path in rest_pdfs:
        writer.append(str(path))
    with output.open("wb") as target:
        writer.write(target)


def main() -> None:
    STATES.mkdir(exist_ok=True)
    slides = parse_slides()
    if len(PdfReader(str(FIRST_THREE)).pages) != 3:
        raise RuntimeError("ppt_first_3_pages.pdf must contain exactly three pages")

    batches = [slides[index : index + 10] for index in range(0, len(slides), 10)]
    rendered: list[Path] = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        for batch in batches:
            first = batch[0]["page"]
            last = batch[-1]["page"]
            html_path = STATES / f"slides_{first:02d}-{last:02d}.html"
            pdf_path = STATES / f"slides_{first:02d}-{last:02d}.pdf"
            html_path.write_text(document(batch), encoding="utf-8")
            render_pdf(html_path, pdf_path, browser)
            rendered.append(pdf_path)

            checkpoint = STATES / f"ppt_progress_{last:02d}.pdf"
            combine(checkpoint, rendered)
            expected_pages = last
            actual_pages = len(PdfReader(str(checkpoint)).pages)
            if actual_pages != expected_pages:
                raise RuntimeError(f"Checkpoint {last} has {actual_pages} pages, expected {expected_pages}")
            print(f"Saved {checkpoint.relative_to(ROOT)} ({actual_pages} pages)", flush=True)
        browser.close()

    combine(OUTPUT, rendered)
    output_reader = PdfReader(str(OUTPUT))
    if len(output_reader.pages) != 40:
        raise RuntimeError(f"Final PDF has {len(output_reader.pages)} pages, expected 40")
    if any(abs(float(page.mediabox.width) - 960) > 1 for page in output_reader.pages):
        raise RuntimeError("Final PDF page width does not match the 16:9 reference")
    print(f"Wrote {OUTPUT.name} ({len(output_reader.pages)} pages)")


if __name__ == "__main__":
    main()