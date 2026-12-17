---
nivel: A1
tipo: gramatica
objetivos: [A1-GRA-18, A1-GRA-23, A1-GRA-24, A2-GRA-12, A2-GRA-16, A2-GRA-23]
fecha: 2026-12-17
duracion_estimada: consulta
assets: [assets/100-verbos.pdf, assets/fuente/]
---

# Los 100 verbos más usados — Глаго́лы

> **Para qué:** tener en una A4 los 100 verbos más frecuentes conjugados (presente, o futuro si es perfectivo), con su pareja de aspecto, el caso que piden y un ejemplo. Es una chuleta de consulta, sin ejercicios: lo que se haga mirándola no cuenta para la regla de dominio.

- **PDF:** [assets/100-verbos.pdf](assets/100-verbos.pdf) (A4, 3 páginas, estilo sobrio de Азбука: el color es el caso que pide el verbo; la letra resaltada en dorado es la consonante que cambia).
- **Origen:** la chuleta «100 verbos rusos - cheatsheet» (Vol. 1, 08/11/2026), hecha con el prompt [100-verbos](../../../../recursos/prompts/100-verbos.md) y pasada a este sistema el 2026-12-17.

## Contenido

1. **Página 1 (verbos 1-50):** ser, estar, tener y básicos (20); percepción y emoción (15); movimiento (15).
2. **Página 2 (verbos 51-100):** vida diaria (15); dar, tomar, comunicar (15); resto de alta frecuencia (20).
3. **Página 3, resumen:** las 3 terminaciones regulares, patrones (-овать, -авать, -ся / -сь), la consonante que cambia, los 10 irregulares, trampas para hispanohablantes (el caso que no es el del español), «Mis trampas» (E23, E40, E02 y E41) y cómo leer cada ficha.

Cada ficha de verbo: infinitivo con acento, significado, las 6 formas (я, ты, он / мы, вы, они), nota (pareja perfectiva o imperfectiva, uso), régimen por color de caso y ejemplo con traducción.

## Cambios respecto al original

- Diseño Азбука (Onest, tinta sobre blanco, color solo en el caso y en la letra que cambia), igual que las demás chuletas del repo.
- Los 100 ejemplos llevan ahora el acento marcado (regla de `AGENTS.md` para A1-B1).
- Corregido: la pareja perfectiva de зака́нчиваться es **зако́нчиться** (el original ponía «зако́нчится», que es la 3.ª persona).
- Añadida la caja «Mis trampas» con los errores de `ERRORES.md` que tienen que ver con verbos.
- Las 600 formas conjugadas se han cotejado con el original y coinciden.

## Regenerar el PDF

En `assets/fuente/`: `verbos.txt` (los 100 verbos: una ficha por bloque; para corregir un verbo, se cambia aquí), `resumen.html` (página 3), `leyenda.html`, `verbos.css` (diseño), `base.css` y `tokens.css` (comunes con las otras chuletas), `build.py` y `datos.py` (montan `src.html`) y `render.py` (genera el PDF).

```bash
cd fichas/A1/gramatica/100-verbos/assets/fuente
pip install playwright && playwright install chromium   # una vez
python3 build.py && python3 render.py ../100-verbos.pdf
rm -f ficha.html
```

`render.py` avisa si algo se sale del ancho útil (A4 con 9 mm de margen lateral = 726 px) o si una página se pasa de alto.
