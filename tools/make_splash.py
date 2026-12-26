#!/usr/bin/env python3
"""產生 iOS 啟動畫面 splash/splash-<寬>x<高>.png（深色底 + 置中圖示 + App 名稱）。
用法：python3 tools/make_splash.py   需求：pillow。尺寸需與 index.html 的 apple-touch-startup-image 一致。"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
SIZES = [(1320,2868),(1206,2622),(1290,2796),(1179,2556),(1284,2778),(1170,2532),(1125,2436),(1242,2688),(828,1792),(750,1334),(2048,2732),(1668,2388),(1640,2360),(1620,2160)]
BG = (10, 12, 16)  # 與 App 深色背景 #0A0C10 相同
icon = Image.open(ROOT / "icon-512.png").convert("RGBA")
font = None
for f in ["/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc", "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc"]:
    if Path(f).exists(): font = f; break
out = ROOT / "splash"; out.mkdir(exist_ok=True)
for w, h in SIZES:
    img = Image.new("RGB", (w, h), BG)
    s = int(min(w, h) * 0.26)                       # 圖示邊長
    ic = icon.resize((s, s), Image.LANCZOS)
    y = int(h * 0.5 - s * 0.62)
    img.paste(ic, ((w - s) // 2, y), ic)
    if font:
        d = ImageDraw.Draw(img); ft = ImageFont.truetype(font, int(s * 0.17))
        t = "QR掃描器"; tw = d.textlength(t, font=ft)
        d.text(((w - tw) / 2, y + s + int(s * 0.16)), t, font=ft, fill=(242, 244, 248))
    img.save(out / f"splash-{w}x{h}.png", optimize=True)
print("✓ 已產生", len(SIZES), "張啟動畫面；字型：", font or "（找不到 CJK 字型，僅圖示）")
