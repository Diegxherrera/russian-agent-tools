"""src.html -> ficha.html (` = acento) -> PDF A4 con pie de página. Avisa si algo se sale del ancho útil."""
import sys, re, pathlib
from playwright.sync_api import sync_playwright
ANCHO_UTIL = 726   # A4 con 9 mm por lado
d = pathlib.Path(__file__).parent
h = (d / "src.html").read_text(encoding="utf8")
h = re.sub(r"([А-ЯЁа-яё])`", lambda m: f'<span class="st{" up" if m.group(1).isupper() else ""}">{m.group(1)}</span>', h)
(d / "ficha.html").write_text(h, encoding="utf8")
foot = '''<div style="width:100%;padding:0 9mm;font-family:sans-serif;font-size:6.5pt;color:#555B6B;display:flex;justify-content:space-between;">
<span>Verbos de A1 y A2</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'''
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": ANCHO_UTIL, "height": 1200})
    pg.emulate_media(media="print"); pg.goto((d / "ficha.html").as_uri()); pg.wait_for_timeout(700)
    sw = pg.evaluate("document.documentElement.scrollWidth"); print("scrollWidth", sw, "(máx", ANCHO_UTIL, ")")
    if sw > ANCHO_UTIL: print("AVISO: algo se sale", sw - ANCHO_UTIL, "px")
    pg.pdf(path=sys.argv[1], format="A4", print_background=True, prefer_css_page_size=True,
           display_header_footer=True, header_template="<div></div>", footer_template=foot)
    b.close()
