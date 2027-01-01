#!/usr/bin/env python3
import zipfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path("/workspace/softrank/peptides-bulk/peptidoscolombia.co")
KITS = BASE / "browser-kits"
SHOTS = BASE / "screenshots"
KITS.mkdir(parents=True, exist_ok=True)
SHOTS.mkdir(parents=True, exist_ok=True)

def make_icon(path: Path, size: int, bg: tuple, accent: tuple, label: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    im = Image.new("RGBA", (size, size), bg + (255,))
    d = ImageDraw.Draw(im)
    pad = max(2, size // 10)
    d.rounded_rectangle([pad, pad, size - pad, size - pad], radius=max(3, size // 5), outline=accent + (255,), width=max(2, size // 18))
    cx, cy = size // 2, size // 2
    r = size // 5
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=accent + (255,))
    im.save(path, "PNG")

def make_banner(path: Path, w: int, h: int, bg: tuple, card: tuple, accent: tuple, title: str, subtitle: str, rows: list):
    path.parent.mkdir(parents=True, exist_ok=True)
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([w//14, h//12, w - w//14, h - h//12], radius=24, fill=card, outline=accent, width=3)
    d.rectangle([w//14, h//12, w - w//14, h//12 + 12], fill=accent)
    try:
        f_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(24, w // 26))
        f_sub = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", max(16, w // 48))
        f_row = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(18, w // 40))
    except Exception:
        f_title = f_sub = f_row = ImageFont.load_default()
    x0 = w // 10
    y = h // 6
    d.text((x0, y), title, fill=(248, 250, 252), font=f_title)
    d.text((x0, y + max(36, h // 12)), subtitle, fill=(148, 163, 184), font=f_sub)
    ry = y + max(90, h // 5)
    for k, v in rows:
        d.rounded_rectangle([x0, ry, w - x0, ry + max(48, h // 10)], radius=12, fill=bg, outline=(51, 65, 85), width=2)
        d.text((x0 + 20, ry + 14), k, fill=(203, 213, 225), font=f_sub)
        d.text((w // 2, ry + 12), v, fill=accent, font=f_row)
        ry += max(62, h // 8)
    d.text((x0, h - h // 8 - 10), "For laboratory research use only. Not medical advice.", fill=(148, 163, 184), font=f_sub)
    im.save(path, "PNG")

# Icons for Firefox (Tool B) and Edge (Tool D)
for sz in (16, 48, 128):
    make_icon(BASE / f"lyophilized-stability-desk/extensions/firefox/icons/icon{sz}.png", sz, (11, 19, 43), (91, 192, 190), "CS")
    make_icon(BASE / f"vial-lot-budgeter/extensions/edge/icons/icon{sz}.png", sz, (15, 23, 42), (56, 189, 248), "VB")

# Store graphics
make_icon(SHOTS / "edge-logo-300x300.png", 300, (15, 23, 42), (56, 189, 248), "VB")
make_banner(SHOTS / "edge-tile-440x280.png", 440, 280, (15, 23, 42), (30, 41, 59), (56, 189, 248),
            "Lab Vial Lot Budgeter", "Tiered single-batch study calculator", [("5-9 Vials", "-15%"), ("10+ Vials", "-20%")])
make_banner(SHOTS / "edge-screenshot-1280x800.png", 1280, 800, (15, 23, 42), (30, 41, 59), (56, 189, 248),
            "Lab Vial Lot Budgeter", "Offline tiered procurement & cost-per-mg calculator",
            [("Study Lot Size", "10 vials (10 mg each)"), ("Tier Volume Discount", "20% automatic"), ("Effective Cost / mg", "Calculated offline"), ("Permissions Required", "None (100% offline)")])
make_banner(SHOTS / "firefox-screenshot-1280x800.png", 1280, 800, (11, 19, 43), (28, 37, 65), (91, 192, 190),
            "Lab Cold-Storage Desk", "Offline 2-8 C reagent stability & thermal excursion checker",
            [("Reagent Form", "Lyophilized / Reconstituted"), ("Storage Window (2-8 C)", "180 days baseline"), ("Excursion Check", "Degree-hours above 8 C"), ("Data Collection", "None (offline)")])
make_icon(SHOTS / "amazon-icon-512x512.png", 512, (11, 19, 43), (91, 192, 190), "CS")
make_banner(SHOTS / "amazon-feature-1024x500.png", 1024, 500, (11, 19, 43), (28, 37, 65), (91, 192, 190),
            "Lab Cold-Storage Desk", "2-8 C Stability & Excursion Evaluator for Research Labs",
            [("Offline Shelf-Life Estimator", "-80 C / -20 C / 2-8 C"), ("Thermal Excursion Audit", "Instant degree-hour status")])
make_banner(SHOTS / "amazon-phone-1080x1920.png", 1080, 1920, (11, 19, 43), (28, 37, 65), (91, 192, 190),
            "Lab Cold-Storage Desk", "Offline Reagent Stability Calculator",
            [("Form", "Lyophilized"), ("Storage Temp", "4 C (2-8 C range)"), ("Baseline Window", "180 days"), ("Excursion Load", "28.0 deg-h"), ("Status", "NORMAL")])

# Zip Edge and Firefox extensions
def zip_dir(src: Path, out: Path):
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(src.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(src))

zip_dir(BASE / "vial-lot-budgeter/extensions/edge", KITS / "edge-ext.zip")
zip_dir(BASE / "lyophilized-stability-desk/extensions/firefox", KITS / "firefox-ext.zip")
print("Built icons, screenshots, edge-ext.zip, firefox-ext.zip")
