"""src.html -> casos.html (` = acento de estrés) -> PDF A4. Mide ancho y alto en modo impresión."""
import sys, pathlib
from playwright.sync_api import sync_playwright

ANCHO_UTIL = 726
ALTO_UTIL = 1062
d = pathlib.Path(__file__).parent
import re
html = (d / "src.html").read_text(encoding="utf8")
html = re.sub(r"([А-ЯЁа-яё])`", lambda m: f'<span class="st{" up" if m.group(1).isupper() else ""}">{m.group(1)}</span>', html)
(d / "ficha.html").write_text(html, encoding="utf8")
out = sys.argv[1]

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": ANCHO_UTIL, "height": 2200})
    pg.emulate_media(media="print")
    pg.goto((d / "ficha.html").as_uri())
    pg.wait_for_timeout(700)
    sw = pg.evaluate("document.documentElement.scrollWidth")
    print("scrollWidth", sw, "(máx", ANCHO_UTIL, ")")
    if sw > ANCHO_UTIL:
        print("AVISO: algo se sale", sw - ANCHO_UTIL, "px por la derecha")
    info = pg.evaluate("""() => [...document.querySelectorAll('.page')].map(p => {
        const r = p.getBoundingClientRect();
        let maxB = 0, wide = [];
        p.querySelectorAll('*').forEach(e => { const q = e.getBoundingClientRect();
            if (q.height) maxB = Math.max(maxB, q.bottom - r.top);
            if (q.right - r.left > %d + 0.5) wide.push(e.tagName + '.' + e.className + ' ' + Math.round(q.right - r.left)); });
        const sp = p.querySelector('.spacer'), tr = p.querySelector('.trampas ul');
        return {alto: Math.round(r.height), contenido: Math.round(maxB),
                spacer: sp ? Math.round(sp.getBoundingClientRect().height) : null,
                trampas_ul: tr ? [tr.scrollHeight, tr.clientHeight] : null, wide: wide.slice(0, 8)};
    })""" % ANCHO_UTIL)
    for i, x in enumerate(info):
        print("página", i + 1, x)
        if x["contenido"] > ALTO_UTIL:
            print("AVISO: la página", i + 1, "se pasa de alto")
    fonts = pg.evaluate("() => [...document.fonts].filter(f => f.status === 'loaded').map(f => f.family + ' ' + f.weight)")
    print("fuentes cargadas:", sorted(set(fonts)))
    pg.pdf(path=out, format="A4", print_background=True, prefer_css_page_size=True)
    b.close()
