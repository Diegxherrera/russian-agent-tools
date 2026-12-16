# Casos gramaticales: chuleta (A5, 1 cara)

Chuleta de consulta de los casos en singular, nivel A1-A2, con el estilo sobrio de Азбука: tinta sobre blanco y color solo en el caso y la terminación.

- **PDF:** [casos-gramaticales-chuleta.pdf](casos-gramaticales-chuleta.pdf)
- **Contenido:** 1 Terminaciones (con recuadros «Ojo»: palabras blandas, las de -ия, ortografía) · 2 Posesivos · 3 Pronombres (recuadros «Ojo»: моей, н- tras preposición) · Mis trampas (errores de `ERRORES.md`: E01, E07, E16, E26, E28, E30 y otros)
- **Fuera de esta versión:** el bloque «¿Qué hay en la frase?» (pendiente de repensar) y la cara de práctica (rejilla, plantillas y banco de palabras).

## Regenerar

En `fuente/`: `src.html` (contenido; un acento grave ` tras una vocal marca el acento tónico), `chuleta.css` (diseño), `tokens.css` (colores y fuentes de Азбука) y `fonts/` (Onest).

```bash
cd recursos/chuletas/2026-12-16-casos-gramaticales/fuente
pip install playwright && playwright install chromium   # una vez
python3 render.py ../casos-gramaticales-chuleta.pdf
```

`render.py` avisa si algo se sale del ancho útil (A5 con 10 mm de margen = 483 px) o si la página se pasa de alto. Borra después el `ficha.html` intermedio.
