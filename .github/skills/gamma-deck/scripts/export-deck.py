import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from pptx import Presentation
from pptx.util import Inches

def export(html_path: str):
    src = Path(html_path).resolve()
    out_pdf = src.with_suffix(".pdf")
    out_pptx = src.with_suffix(".pptx")
    tmp_dir = src.parent / ".slide_renders"
    tmp_dir.mkdir(exist_ok=True)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=2)
        page.goto(src.as_uri(), wait_until="networkidle")
        page.pdf(path=str(out_pdf), width="1280px", height="720px", print_background=True)

        slides = page.locator(".slide")
        for i in range(slides.count()):
            img_path = tmp_dir / f"slide_{i+1:02d}.png"
            slides.nth(i).screenshot(path=str(img_path))
            slide = prs.slides.add_slide(blank)
            slide.shapes.add_picture(str(img_path), Inches(0), Inches(0), width=prs.slide_width, height=prs.slide_height)

        browser.close()

    prs.save(str(out_pptx))
    print(f"Exported: {out_pdf.name} and {out_pptx.name}")

if __name__ == "__main__":
    export(sys.argv[1] if len(sys.argv) > 1 else "deck.html")