"""verbos.txt + resumen.html -> src.html (acentos con ` para render.py)."""
import re, html, pathlib, unicodedata
from datos import cargar

D = pathlib.Path(__file__).parent
VOC = set("аеёиоуыэюя")
CASO = {"acus.": "acu", "dat.": "dat", "gen.": "gen", "instr.": "ins", "prep.": "pre"}


def clusters(w):
    """Letras con su acento combinante pegado."""
    w = unicodedata.normalize("NFC", w)
    out = []
    for ch in w:
        if ch == "\u0301" and out:
            out[-1] += ch
        else:
            out.append(ch)
    return out


def base(c):
    return c.replace("\u0301", "").replace("ё", "е").lower()


def tallo(inf, flags):
    s = base("".join(clusters(inf)))
    s = re.sub(r"(ся|сь)$", "", s)
    if "raiz" in flags:
        return re.sub(r"ть$", "", s), "raiz"
    if s.endswith("чь"):
        return s[:-1], "cambia"          # мочь -> моч
    s = re.sub(r"(ть|ти)$", "", s)
    s = re.sub(r"[аяеи]$", "", s)
    return s, "cambia"


def marca(form, inf, flags):
    """Resalta la consonante que cambia respecto al infinitivo."""
    cl = clusters(form)
    b = [base(c) for c in cl]
    if not ({"cambia", "raiz"} & set(flags)):
        return "".join(cl)
    st, modo = tallo(inf, flags)
    w = "".join(b)
    ini = fin = None
    if modo == "raiz":
        if w.startswith(st) and len(b) > len(st) and b[len(st)] not in VOC:
            ini, fin = len(st), len(st) + 1
    elif w.startswith(st):
        # epéntesis: б, п, в, м + л (люблю́, сплю, гото́влю)
        if len(b) > len(st) and b[len(st)] == "л" and st[-1] in "бпвм":
            ini, fin = len(st), len(st) + 1
    else:
        i = 0
        while i < min(len(st), len(b)) and st[i] == b[i]:
            i += 1
        j = i
        while j < len(b) and b[j] not in VOC and b[j] not in "ьъ":
            j += 1
        if j > i:
            ini, fin = i, j
    if ini is None:
        return "".join(cl)
    return "".join(cl[:ini]) + '<b class="ch">' + "".join(cl[ini:fin]) + "</b>" + "".join(cl[fin:])


def rec_html(r):
    if not r:
        return ""
    pat = r"\+ (?:[а-яё/]+ \+ )?(?:acus\.|dat\.|gen\.|instr\.|prep\.|infinitivo|nom\.)(?: \([^)]*\))?"
    chips = re.findall(pat, r)
    if chips and re.sub(pat, "", r).strip(" +") == "":
        out = []
        for c in chips:
            k = next((v for k2, v in CASO.items() if c.split(" (")[0].endswith(k2)), "otro")
            out.append(f'<span class="rc {k}">{html.escape(c)}</span>')
        return "".join(out)
    # texto libre (жени́ться, sin complemento): colorea solo los casos
    t = html.escape(r)
    for k2, v in CASO.items():
        t = t.replace(k2, f'<span class="rcw {v}">{k2}</span>')
    return f'<span class="rc otro libre">{t}</span>'


TAGS = {"uni": '<span class="tg uni">UNI →</span>', "multi": '<span class="tg multi">MULTI ⇄</span>',
        "pf": '<span class="tg pf">PERF · FUT</span>', "futuro": '<span class="tg pf">SOLO FUT.</span>'}


def tarjeta(v, n):
    f = [marca(x, v["inf"], v["flags"]) for x in v["f"]]
    pr = ["я", "ты", "он", "мы", "вы", "они"]
    tags = "".join(TAGS[t] for t in v["flags"] if t in TAGS)
    filas = "".join(f'<span class="p">{pr[i]}</span><span class="x">{f[i]}</span>'
                    f'<span class="p">{pr[i+3]}</span><span class="x">{f[i+3]}</span>' for i in range(3))
    nota = f'<div class="nt">{html.escape(v["n"])}</div>' if v.get("n") else '<div class="nt vac"></div>'
    lmax = max(len([c for c in clusters(x)]) for x in v["f"])
    cls = " l15" if lmax >= 15 else " l14" if lmax >= 14 else " l13" if lmax >= 13 else " l12" if lmax >= 12 else " l11" if lmax >= 11 else ""
    return f'''<div class="vb{cls}">
  <div class="hd"><span class="num">{n}</span><span class="inf">{v["inf"]}</span><span class="mn">{html.escape(v["mean"])}</span>{tags}</div>
  <div class="cj">{filas}</div>
  {nota}
  <div class="rx">{rec_html(v["r"])}</div>
  <div class="ex">{v["e"]}</div>
  <div class="es">{html.escape(v["s"])}</div>
</div>'''


def seccion(s, n0):
    cards = "\n".join(tarjeta(v, n0 + i) for i, v in enumerate(s["v"]))
    return f'''<section class="sec">
  <div class="sec-h"><div class="n">{s["n"]}</div><div class="t">{s["t"]} <span class="q">{len(s["v"])} verbos</span></div></div>
  <div class="grid">
{cards}
  </div>
</section>'''


def main():
    secs = cargar()
    n = 1
    bloques = []
    for s in secs:
        bloques.append(seccion(s, n))
        n += len(s["v"])
    p1 = "\n".join(bloques[:3])
    p2 = "\n".join(bloques[3:])
    resumen = (D / "resumen.html").read_text(encoding="utf8")
    leyenda = (D / "leyenda.html").read_text(encoding="utf8")
    doc = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Los 100 verbos más usados</title>
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="verbos.css">
</head>
<body>

<!-- ======================= PÁGINA 1: verbos 1-50 ======================= -->
<div class="page">
<header class="mast">
  <img class="logo" src="azbuka-wordmark.svg" alt="азбука">
  <div class="ttl"><h1>Los 100 verbos más usados</h1></div>
  <span class="flag" role="img" aria-label="Rusia"></span>
</header>
{leyenda}
{p1}
<div class="spacer"></div>
<div class="foot"><span>Los 100 verbos más usados - verbos 1-50</span><span>1 / 3</span></div>
</div>

<!-- ======================= PÁGINA 2: verbos 51-100 ======================= -->
<div class="page">
{leyenda}
{p2}
<div class="spacer"></div>
<div class="foot"><span>Los 100 verbos más usados - verbos 51-100</span><span>2 / 3</span></div>
</div>

<!-- ======================= PÁGINA 3: resumen ======================= -->
<div class="page">
{resumen}
<div class="spacer"></div>
<div class="foot"><span>Los 100 verbos más usados - resumen</span><span>3 / 3</span></div>
</div>

</body>
</html>
'''
    # acento combinante -> ` (render.py lo convierte en la marca roja)
    doc = unicodedata.normalize("NFC", doc)
    doc = re.sub(r"([А-ЯЁа-яё])\u0301", r"\1`", doc)
    doc = re.sub(r"([А-ЯЁа-яё])(</b>)`", r"\1`\2", doc)
    (D / "src.html").write_text(doc, encoding="utf8")
    print("src.html escrito")


if __name__ == "__main__":
    main()
