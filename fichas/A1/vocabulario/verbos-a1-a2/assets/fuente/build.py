"""lista.txt + vistos.txt -> src.html (A4). Acentos: combinante -> ` para render.py."""
import re, html, unicodedata, collections, pathlib

D = pathlib.Path(__file__).parent
CASO = {"acus.": "acu", "dat.": "dat", "gen.": "gen", "instr.": "ins", "prep.": "pre", "nom.": "nom"}


def norm(w):
    return unicodedata.normalize("NFC", w).replace("\u0301", "").lower().strip()


V = {}
for item in (D / "vistos.txt").read_text(encoding="utf8").strip().split(";"):
    w, s = item.split(" ")
    V[w] = set(s.split(","))

secs, cur = [], None
for line in (D / "lista.txt").read_text(encoding="utf8").splitlines():
    if not line.strip():
        continue
    if line.startswith("# "):
        cur = [line[2:], []]
        secs.append(cur)
        continue
    cur[1].append([x.strip() for x in line.split("|")])


def visto(impf, pf):
    words = [w.split()[0] for w in re.split(r" / ", impf) + re.split(r" / ", pf) if w != "—"]
    s = set()
    for w in words:
        s |= V.get(norm(w), set())
    lab = []
    if s & {"clase", "vocab", "fichas"}:
        lab.append('<span class="vs cl">clase</span>')
    if "mazo" in s:
        lab.append('<span class="vs mz">mazo</span>')
    if "100" in s:
        lab.append('<span class="vs cv">100</span>')
    return "".join(lab) if lab else '<span class="nuevo">nuevo</span>', bool(lab)


def reg(r):
    if r == "—":
        return '<span class="na">—</span>'
    t = html.escape(r)
    for k, v in CASO.items():
        t = t.replace(k, f'<b class="rcw {v}">{k}</b>')
    return t


def verbo(x):
    if x == "—":
        return '<span class="na">—</span>'
    return " / ".join(f"<b>{p}</b>" if i == 0 else p for i, p in enumerate(x.split(" / ")))


tot = vis = 0
niv = collections.Counter()
nuevos = []
bloques = []
for i, (t, rows) in enumerate(secs, 1):
    trs = []
    for impf, pf, es, rg, nv in rows:
        v, seen = visto(impf, pf)
        tot += 1
        vis += seen
        niv[nv] += 1
        if not seen:
            nuevos.append((nv, impf if pf == "—" else (pf if impf == "—" else f"{impf} / {pf}")))
        trs.append(f'<tr class="{"" if seen else "new"}"><td class="i ru">{verbo(impf)}</td><td class="f ru">{verbo(pf)}</td>'
                   f'<td class="s">{html.escape(es)}</td><td class="r">{reg(rg)}</td>'
                   f'<td class="l"><span class="lvl {nv.lower()}">{nv}</span></td><td class="v">{v}</td></tr>')
    bloques.append(f'''<section class="sec">
  <div class="sec-h"><div class="n">{i}</div><div class="t">{t} <span class="q">{len(rows)} verbos</span></div></div>
  <table class="vl">
    <colgroup><col style="width:19%"><col style="width:17%"><col><col style="width:20%"><col style="width:28px"><col style="width:98px"></colgroup>
    <tbody>
{chr(10).join(trs)}
    </tbody>
  </table>
</section>''')

thead = '''<div class="colh"><span style="width:19%">Imperfectivo</span><span style="width:17%">Perfectivo</span><span class="fx">Significado</span><span style="width:20%">Régimen</span><span style="width:28px">Nivel</span><span style="width:98px">Visto</span></div>'''

resumen = f'''<p class="resumen"><b>{tot} verbos</b>: {niv["A1"]} de A1, {niv["A2"]} de A2 y {niv["B1"]} de B1 que ya te han salido. <b>{vis} ya vistos</b>, <span class="nuevo">nuevo</span> {tot - vis}. Cada fila es una pareja: se aprenden juntas.
<span class="leg"><span class="vs cl">clase</span> clases, historial y vocabulario <span class="vs mz">mazo</span> BoostRussian <span class="vs cv">100</span> chuleta de 100 verbos <span class="sepl"></span> régimen: <b class="rcw acu">acus.</b> <b class="rcw dat">dat.</b> <b class="rcw gen">gen.</b> <b class="rcw ins">instr.</b> <b class="rcw pre">prep.</b></span></p>'''

doc = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Verbos de A1 y A2</title>
<link rel="stylesheet" href="tokens.css">
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="lista.css">
</head>
<body>
<div class="flujo">
<header class="mast">
  <img class="logo" src="azbuka-wordmark.svg" alt="азбука">
  <div class="ttl"><h1>Verbos de A1 y A2</h1></div>
  <span class="flag" role="img" aria-label="Rusia"></span>
</header>
{resumen}
{thead}
{chr(10).join(bloques)}
</div>
</body>
</html>
'''
doc = unicodedata.normalize("NFC", doc)
doc = re.sub(r"([А-ЯЁа-яё])\u0301", r"\1`", doc)
(D / "src.html").write_text(doc, encoding="utf8")
print("filas", tot, "vistos", vis, dict(niv))
