---
nivel: B1
tipo: gramatica
objetivos: [B1-GRA-26, A1-GRA-05, A1-GRA-06, A1-GRA-07, A1-GRA-08, A1-GRA-10, A1-GRA-11, A2-GRA-06]
fecha: 2026-12-17
duracion_estimada: consulta
assets: [assets/preposiciones-y-sus-casos.pdf, assets/fuente/]
---

# Preposiciones y sus casos — Предло́ги

> **Para qué:** saber en 5 segundos qué caso pide cada preposición. Es una chuleta de consulta, sin ejercicios: un acierto con ella delante no cuenta para la regla de dominio.

- **PDF:** [assets/preposiciones-y-sus-casos.pdf](assets/preposiciones-y-sus-casos.pdf) (A5, 4 páginas = 2 hojas a doble cara, estilo sobrio de Азбука: el color es el caso).

## Contenido

1. **¿Dónde? ¿Adónde? ¿De dónde?** в / на / у (dónde), в / на / к (adónde), из / с / от (de dónde), y la lista de lugares que van con на.
2. **Una preposición, varios casos:** в, на, за, под, с, о y по, y cómo cambia el sentido según el caso. Recuadro «Ojo»: во, со, ко, об, обо.
3. **Genitivo** (25 preposiciones, de без a насчёт). Recuadros «Ojo»: для + nombre frente a что́бы + verbo (E34) y las tres formas de «durante».
4. **Dativo** (к, по, благодаря́, навстре́чу, согла́сно, вопреки́).
5. **Acusativo** (в, на, за, че́рез, под, про, несмотря́ на, о, сквозь, по, спустя́). Recuadro «Ojo»: на / за / че́рез неде́лю, неде́лю sin preposición y на э́той неде́ле.
6. **Instrumental** (с, вме́сте с, ря́дом с, за, пе́ред, под, над, ме́жду, в связи́ с).
7. **Preposicional** (в, на, о, при, по). Recuadro «Ojo»: н- tras preposición.
8. **Mis trampas:** E12, E13 y E38 (в / на y el -е del preposicional), E14 (во вто́рник), E03 (с + instrumental), E28 (ме́жду), E34 (для / что́бы) y E21 (horas).

Las preposiciones marcadas **B1** son para más adelante: se reconocen, pero no hace falta producirlas en A1-A2. Base: `recursos/tablas-gramaticales.md`, sección 8.

## Regenerar el PDF

En `assets/fuente/`: `src.html` (contenido; un acento grave ` tras una vocal marca el acento tónico), `base.css` (diseño común con la chuleta de casos), `prep.css` (lo propio de esta), `tokens.css` (colores y fuentes de Азбука) y `fonts/` (Onest).

```bash
cd fichas/B1/gramatica/preposiciones-y-sus-casos/assets/fuente
pip install playwright && playwright install chromium   # una vez
python3 render.py ../preposiciones-y-sus-casos.pdf
rm -f ficha.html
```

`render.py` avisa si algo se sale del ancho útil (A5 con 10 mm de margen = 483 px) o si una página se pasa de alto.
