---
nivel: A1
tipo: gramatica
objetivos: [A1-GRA-05, A1-GRA-07, A1-GRA-08, A1-GRA-10, A1-GRA-11, A1-GRA-12, A1-GRA-13, A2-GRA-06]
fecha: 2026-12-16
duracion_estimada: consulta
assets: [assets/casos-gramaticales-chuleta.pdf, assets/fuente/]
---

# Casos gramaticales: chuleta — Падежи́

> **Para qué:** tener a mano en una hoja A5 las terminaciones de los casos en singular, los posesivos, los pronombres y tus errores recurrentes. Es una chuleta de consulta, sin ejercicios: un acierto con ella delante no cuenta para la regla de dominio.

- **PDF:** [assets/casos-gramaticales-chuleta.pdf](assets/casos-gramaticales-chuleta.pdf) (A5, 1 cara, estilo sobrio de Азбука: color solo en el caso y la terminación).

## Contenido

1. **Terminaciones** de los 6 casos en singular, con recuadros «Ojo»: palabras blandas, las de -ия y ortografía.
2. **Posesivos** (мой, твой, наш, ваш; его, её, их invariables).
3. **Pronombres** personales en todos los casos, con recuadros «Ojo»: мое́й y н- tras preposición (к нему́, с ней, у них).
4. **Mis trampas:** errores de `ERRORES.md` (E01, E07, E16, E26, E28, E30 y otros).

Fuera de esta versión: el bloque «¿Qué hay en la frase?» (pendiente de repensar, ver `PENDIENTES.md`) y la cara de práctica (rejilla, plantillas y banco de palabras). Prompt y versiones: `recursos/prompts/chuleta-casos-a5.md`.

## Regenerar el PDF

En `assets/fuente/`: `src.html` (contenido; un acento grave ` tras una vocal marca el acento tónico), `chuleta.css` (diseño), `tokens.css` (colores y fuentes de Азбука) y `fonts/` (Onest).

```bash
cd fichas/A1/gramatica/2026-12-16-casos-gramaticales-chuleta/assets/fuente
pip install playwright && playwright install chromium   # una vez
python3 render.py ../casos-gramaticales-chuleta.pdf
rm -f ficha.html
```

`render.py` avisa si algo se sale del ancho útil (A5 con 10 mm de margen = 483 px) o si la página se pasa de alto.
