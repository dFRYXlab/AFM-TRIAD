"""Create 1280x640 social preview / project cover from verified outputs (ASCII text only)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

P = Path(__file__).resolve().parents[1]
ov = Image.open(P / "figures" / "overview_triad.png").convert("RGB")
W, H = 1280, 640
canvas = Image.new("RGB", (W, H), (255, 255, 255))
d = ImageDraw.Draw(canvas)
R = "C:/Windows/Fonts/"
f1 = ImageFont.truetype(R + "arialbd.ttf", 54)
f2 = ImageFont.truetype(R + "arialbd.ttf", 25)
f3 = ImageFont.truetype(R + "arial.ttf", 19)
f4 = ImageFont.truetype(R + "arial.ttf", 16)
d.rectangle([0, 0, 18, H], fill=(31, 58, 95))
d.text((48, 32), "AFM TRIAD", font=f1, fill=(17, 24, 39))
d.text((50, 102), "Thermal drift twin  |  Image quality score  |  Force-curve reconstruction", font=f2, fill=(31, 58, 95))
d.text((50, 142), "Three independent AFM studies and one offline scientific workbench  |  github.com/dFRYXlab/AFM-TRIAD", font=f3, fill=(55, 65, 81))
maxw, maxh = 1180, 430
ar = ov.width / ov.height
w = maxw; h = int(w / ar)
if h > maxh:
    h = maxh; w = int(h * ar)
ovr = ov.resize((w, h), Image.LANCZOS)
canvas.paste(ovr, ((W - w) // 2, 185 + (maxh - h) // 2))
d.text((50, 612), "Representative verified outputs  |  2.10 synthetic  |  1.12 real NHF scans  |  1.14 offline force-curve evaluation", font=f4, fill=(75, 85, 99))
out = P / "previews" / "social-preview-1280x640.png"
canvas.save(out)
print("saved", out, canvas.size)
