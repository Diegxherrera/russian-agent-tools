# Vocabulario acumulado

Todo el vocabulario que sale en clases y sesiones, en un solo sitio y por temas. Es la fuente para los mazos de **BoostRussian** (SRS).

## Formato

Un archivo por nivel (`A1.md`, `A2.md`…). Cada `## Tema` es un mazo y cada fila una tarjeta:

| ruso | español | inglés | notas | clase |
|---|---|---|---|---|

- **ruso:** con acento (U+0301) y ё. Verbos en infinitivo; si hace falta, primera y segunda persona en notas.
- **notas:** género si no es evidente, caso que pide, irregularidades, pareja de aspecto.
- **clase:** `U24` = Урок 24; `S` = salió en una sesión con el agente.

Lo actualizan `registrar-clase` (vocabulario de cada clase) y `registrar-sesion` (palabras nuevas de la sesión). No se repite una palabra que ya esté en el archivo: se amplían sus notas.

## Exportar a BoostRussian

```bash
python3 scripts/exportar_boostrussian.py                # todos los temas → export/
python3 scripts/exportar_boostrussian.py --tema ciudad  # solo un tema
python3 scripts/exportar_boostrussian.py --excluir ~/Documents/Idiomas/Русский/Decks   # sin duplicar lo que ya tienes en mazos
```

Genera `export/boostrussian_<tema>_<nivel>.json` con el mismo formato que los mazos existentes (`{"cards": [{russian, english, spanish, notes, cardType, lemma, tags}]}`). La carpeta `export/` no se sube al repositorio.
