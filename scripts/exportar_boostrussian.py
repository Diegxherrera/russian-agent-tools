#!/usr/bin/env python3
"""Exporta vocabulario/<NIVEL>.md a mazos JSON de BoostRussian.

Cada sección «## Tema» de vocabulario/A1.md, A2.md… se convierte en
export/boostrussian_<tema>_<nivel>.json con el formato de los mazos existentes:
{"cards": [{"russian", "english", "spanish", "notes", "cardType", "lemma", "tags"}]}

Uso:
  python3 scripts/exportar_boostrussian.py
  python3 scripts/exportar_boostrussian.py --tema ciudad --nivel A1
  python3 scripts/exportar_boostrussian.py --excluir ~/Documents/Idiomas/Русский/Decks
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ACENTO = "́"


def slug(texto: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", texto)
    sin_tildes = "".join(c for c in sin_tildes if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", "-", sin_tildes.lower()).strip("-")


def lema(ruso: str) -> str:
    """Quita los acentos de intensidad (U+0301) sin tocar la ё."""
    return unicodedata.normalize("NFC", ruso.replace(ACENTO, "")).strip()


def leer_temas(archivo: Path) -> dict[str, list[dict]]:
    temas: dict[str, list[dict]] = {}
    tema = None
    for linea in archivo.read_text(encoding="utf-8").splitlines():
        if linea.startswith("## "):
            tema = linea[3:].strip()
            temas[tema] = []
            continue
        if tema is None or not linea.startswith("|"):
            continue
        celdas = [c.strip() for c in linea.strip().strip("|").split("|")]
        if len(celdas) < 5 or celdas[0] in ("ruso", "") or set(celdas[0]) <= set("-: "):
            continue
        ruso, espanol, ingles, notas, clase = celdas[:5]
        temas[tema].append(
            {
                "russian": ruso,
                "english": ingles,
                "spanish": espanol,
                "notes": notas,
                "cardType": "vocab",
                "lemma": lema(ruso),
                "tags": [slug(tema)] + ([clase.lower()] if clase else []),
            }
        )
    return temas


def lemas_existentes(carpeta: Path) -> set[str]:
    vistos: set[str] = set()
    for mazo in carpeta.expanduser().glob("*.json"):
        try:
            datos = json.loads(mazo.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            print(f"aviso: no se pudo leer {mazo}", file=sys.stderr)
            continue
        for tarjeta in datos.get("cards", []):
            vistos.add(lema(tarjeta.get("lemma") or tarjeta.get("russian", "")))
    return vistos


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--nivel", help="A1, A2… (por defecto, todos los archivos de vocabulario/)")
    parser.add_argument("--tema", help="exporta solo los temas cuyo nombre contenga este texto")
    parser.add_argument("--excluir", help="carpeta con mazos .json ya existentes: omite sus lemas")
    parser.add_argument("--salida", default=str(RAIZ / "export"), help="carpeta de salida (por defecto export/)")
    args = parser.parse_args()

    archivos = sorted((RAIZ / "vocabulario").glob("[ABC][12].md"))
    if args.nivel:
        archivos = [a for a in archivos if a.stem.upper() == args.nivel.upper()]
    if not archivos:
        print("No hay archivos de vocabulario que exportar.", file=sys.stderr)
        return 1

    excluidos = lemas_existentes(Path(args.excluir)) if args.excluir else set()
    salida = Path(args.salida)
    salida.mkdir(parents=True, exist_ok=True)

    total = 0
    for archivo in archivos:
        for tema, tarjetas in leer_temas(archivo).items():
            if args.tema and slug(args.tema) not in slug(tema):
                continue
            nuevas = [t for t in tarjetas if t["lemma"] not in excluidos]
            if not nuevas:
                continue
            destino = salida / f"boostrussian_{slug(tema).replace('-', '_')}_{archivo.stem}.json"
            destino.write_text(json.dumps({"cards": nuevas}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            omitidas = len(tarjetas) - len(nuevas)
            extra = f" ({omitidas} ya estaban en tus mazos)" if omitidas else ""
            print(f"{destino.relative_to(RAIZ) if destino.is_relative_to(RAIZ) else destino}: {len(nuevas)} tarjetas{extra}")
            total += len(nuevas)

    print(f"Total: {total} tarjetas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
