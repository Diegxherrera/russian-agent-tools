---
nivel: A1
tipo: gramatica
objetivos: [A1-GRA-24, A2-GRA-16, A2-GRA-17, A2-GRA-18, A2-GRA-19, A1-GRA-06, A1-GRA-07]
fecha: 2026-12-17
duracion_estimada: consulta
assets: [assets/verbos-de-movimiento.pdf, assets/fuente/]
---

# Verbos de movimiento — Глаго́лы движе́ния

> **Para qué:** elegir en segundos entre иду́ / хожу́ / пойду́ (a pie) y е́ду / е́зжу / пое́ду (en transporte) según la situación y la frecuencia. Es la tabla de la **fase 1** (`METODO.md`): se aprende escribiendo frases con ella delante. Es una chuleta de consulta, sin ejercicios; lo que se haga mirándola no cuenta para la regla de dominio.

- **PDF:** [assets/verbos-de-movimiento.pdf](assets/verbos-de-movimiento.pdf) (A5, 4 páginas = 2 hojas a doble cara). El color dice cuál: azul = en camino, una dirección; rojo = costumbre o ida y vuelta; verde = una vez, salir o ir a algo.

## Contenido

1. **Elige el verbo:** 10 situaciones (ahora, plan, costumbre, fui y volví, iba de camino, se fue, iré, costumbre en futuro, andar en general, ¡vamos!), cada una a pie y en transporte, con ejemplo.
2. **La palabra que lo decide:** сейча́с, ча́сто, ка́ждый день, вчера́, за́втра… y qué verbo piden. Recuadros «Ojo»: ходи́л = был; пошёл ≠ ходи́л.
3. **Conjugación** de идти́, ходи́ть, пойти́, е́хать, е́здить y пое́хать (я, ты, они́ y pasado).
4. **Transporte:** на + preposicional (на авто́бусе, на метро́…), пешко́м, avión (лете́ть / лета́ть, A2); destino en acusativo y origen en genitivo. Recuadro «Ojo»: con movimiento, el destino no lleva -е (E41).
5. **Frases para moverte:** Как е́хать в центр?, Вы выхо́дите на сле́дующей?, переса́дка…
6. **Con prefijo (A2)**, en la página 4: прийти́ / прие́хать, уйти́ / уе́хать, вы́йти / вы́ехать, войти́ / въе́хать, y la conjugación de прийти́, уйти́, вы́йти y прие́хать (приду́, пришёл…). Solo hasta el A2: los demás prefijos son del B1.
7. **Mis trampas:** E02, E41, E42, E39 y E23.

## Regenerar el PDF

En `assets/fuente/`: `src.html` (contenido; un acento grave ` tras una vocal marca el acento tónico), `base.css` y `comun.css` (diseño común con las chuletas de casos y preposiciones), `movim.css` (lo propio de esta), `tokens.css` (colores y fuentes de Азбука) y `fonts/` (Onest).

```bash
cd fichas/A1/gramatica/verbos-de-movimiento/assets/fuente
pip install playwright && playwright install chromium   # una vez
python3 render.py ../verbos-de-movimiento.pdf
rm -f ficha.html
```
