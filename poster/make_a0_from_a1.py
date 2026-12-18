"""Scale the verified A1 poster PDFs (presentation/posters) to A0 (×√2, content unchanged) and export PNG previews."""
from pathlib import Path
from pypdf import PdfReader, PdfWriter, Transformation
import fitz, math
R = Path(__file__).resolve().parents[1]
MAP = {"AFM-Thermal-Drift-2.10-A1.pdf":"TRIAD-Challenge-2.10-A0","AFM-Image-Quality-1.12-A1.pdf":"TRIAD-Challenge-1.12-A0",
       "AFM-Force-Curve-1.14-A1.pdf":"TRIAD-Challenge-1.14-A0","AFM-TRIAD-Integrated-A1.pdf":"TRIAD-Integrated-A0"}
for src, dst in MAP.items():
    w = PdfWriter(clone_from=str(R/"presentation/posters"/src)); s = math.sqrt(2)
    for p in w.pages:
        p.add_transformation(Transformation().scale(s, s))
        W, H = float(p.mediabox.width)*s, float(p.mediabox.height)*s
        p.mediabox.upper_right = (W, H); p.cropbox.upper_right=(W,H); p.trimbox.upper_right=(W,H); p.artbox.upper_right=(W,H)

    out = R/"poster"/f"{dst}.pdf"; w.write(str(out))
    d = fitz.open(str(out)); pg = d[0]
    pg.get_pixmap(dpi=40).save(str(R/"poster"/f"{dst}.png"))
    print(dst, round(pg.rect.width/72*25.4), "x", round(pg.rect.height/72*25.4), "mm")
