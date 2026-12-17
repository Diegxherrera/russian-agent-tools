---
nivel: A1
tipo: gramatica
objetivos: [A1-GRA-24, A2-GRA-16, A2-GRA-17, A2-GRA-18, A2-GRA-19, A1-GRA-06, A1-GRA-07]
fecha: 2026-12-17
duracion_estimada: consulta + 15 min de práctica
assets: [assets/verbos-de-movimiento.pdf, assets/fuente/]
---

# Verbos de movimiento — Глаго́лы движе́ния

> **Para qué:** elegir en segundos entre иду́ / хожу́ / пойду́ (a pie) y е́ду / е́зжу / пое́ду (en transporte) según la situación y la frecuencia. Es la tabla de la **fase 1** (`METODO.md`): se aprende escribiendo con ella delante. Lo que se haga con la tabla no cuenta para la regla de dominio; la comprobación va otro día, sin tabla.

- **PDF:** [assets/verbos-de-movimiento.pdf](assets/verbos-de-movimiento.pdf) (A5, 4 páginas = 2 hojas a doble cara). El color dice cuál: azul = en camino, una dirección; rojo = costumbre o ida y vuelta; verde = una vez, salir o ir a algo.

## Contenido

1. **Elige el verbo:** 10 situaciones (ahora, plan, costumbre, fui y volví, iba de camino, se fue, iré, costumbre en futuro, andar en general, ¡vamos!), cada una a pie y en transporte, con ejemplo.
2. **La palabra que lo decide:** сейча́с, ча́сто, ка́ждый день, вчера́, за́втра… y qué verbo piden. Recuadros «Ojo»: ходи́л = был; пошёл ≠ ходи́л.
3. **Conjugación** de идти́, ходи́ть, пойти́, е́хать, е́здить y пое́хать (я, ты, они́ y pasado).
4. **Transporte:** на + preposicional (на авто́бусе, на метро́…), пешко́м, avión (лете́ть / лета́ть, A2); destino en acusativo y origen en genitivo. Recuadro «Ojo»: con movimiento, el destino no lleva -е (E41).
5. **Frases para moverte:** Как дое́хать до…?, Вы выхо́дите на сле́дующей?, переса́дка…
6. **Con prefijo (A2):** прийти́ / прие́хать, уйти́ / уе́хать, вы́йти / вы́ехать, войти́ / въе́хать, дойти́ / дое́хать до, перейти́ / перее́хать, сходи́ть / съе́здить.
7. **Practica con la tabla delante** (10 huecos) y **8. Escribe sobre ti** (3 frases).
8. **Mis trampas:** E02, E41, E42, E39 y E23.

## Ejercicios (página 4 del PDF)

Elige el verbo y escríbelo conjugado.

1. Сейча́с я ___ в магази́н. *(a pie)*
2. Я ча́сто ___ в спортза́л. *(a pie)*
3. Вчера́ мы ___ в кино́. *(a pie)*
4. Ка́ждый день она́ ___ на рабо́ту на метро́.
5. Куда́ ты ___? — В апте́ку. *(a pie, ahora)*
6. Ле́том они́ ___ в Ита́лию, а сейча́с они́ до́ма.
7. Когда́ мы ___ на авто́бусе, мы разгова́ривали.
8. За́втра я ___ к врачу́. *(a pie, una vez)*
9. Ма́ма ___ в апте́ку и ещё не верну́лась. *(a pie)*
10. Я ре́дко ___ на такси́.

**Escribe sobre ti** (una frase por pregunta): ¿Cómo vas al trabajo y cuánto tardas? · ¿Adónde vas a menudo? ¿Y adónde casi nunca? · ¿Adónde fuiste el fin de semana pasado?

<details>
<summary>Solucionario</summary>

1 иду́ · 2 хожу́ · 3 ходи́ли · 4 е́здит · 5 идёшь · 6 е́здили · 7 е́хали · 8 пойду́ · 9 пошла́ · 10 е́зжу

En el PDF van del revés al pie de la página 4.
</details>

## Regenerar el PDF

En `assets/fuente/`: `src.html` (contenido; un acento grave ` tras una vocal marca el acento tónico), `base.css` y `comun.css` (diseño común con las chuletas de casos y preposiciones), `movim.css` (lo propio de esta), `tokens.css` (colores y fuentes de Азбука) y `fonts/` (Onest).

```bash
cd fichas/A1/gramatica/verbos-de-movimiento/assets/fuente
pip install playwright && playwright install chromium   # una vez
python3 render.py ../verbos-de-movimiento.pdf
rm -f ficha.html
```
