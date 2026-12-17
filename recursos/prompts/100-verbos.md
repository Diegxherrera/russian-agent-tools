# Prompt: los 100 verbos más usados, conjugados (A4, 3 páginas)

> **Hecha (2026-12-17):** el PDF que salió de este prompt (Vol. 1, 08/11/2026) se pasó al sistema de chuletas Азбука: [ficha](../../fichas/A1/gramatica/100-verbos/ficha.md). Los datos de los 100 verbos están en `fichas/A1/gramatica/100-verbos/assets/fuente/verbos.txt`; para corregir un verbo, cámbialo allí y regenera. Corregido al pasarlo: la pareja perfectiva de зака́нчиваться es зако́нчиться (no «зако́нчится»).

Prompt de diseño. Creado el 2026-11-08; revisado el 2026-12-15 para quitar verbos repetidos entre bloques (жить, нравиться, ждать). Al recibir el PDF, revisar a mano las conjugaciones irregulares.

```
Crea un cheatsheet imprimible de los 100 verbos más usados del ruso, conjugados en presente (o futuro simple si es perfectivo), en formato A4 vertical, 2 páginas (50 verbos por página), en cuadrícula de alta densidad pero legible. Idioma de las explicaciones: español. Público: hispanohablante, nivel A1-A2. Estilo coherente con mis cheatsheets anteriores: limpio, tipografía sans con soporte de cirílico, buen contraste para imprimir en color y en blanco y negro.

ESTRUCTURA DE CADA FICHA (una celda del grid, 5 columnas x 10 filas por página)

Cada celda contiene, en este orden:
1) Infinitivo en ruso, en tamaño grande y negrita, con el acento marcado (говори́ть).
2) Traducción al español, en pequeño (hablar, decir).
3) Conjugación en 6 líneas cortas: я / ты / он / мы / вы / они, con la forma verbal y el acento marcado. Los cambios irregulares (la raíz que cambia) resaltados en un color de acento.
4) Régimen en una línea, con el caso que pide, en un chip de color: "+ acusativo", "+ dativo", "+ с + instrumental", "+ о + preposicional", "+ в/на + preposicional (estoy) / acusativo (voy)".
5) Un ejemplo de 5-6 palabras con traducción al español.

CÓDIGO DE COLOR (un color por caso, usado de forma consistente)
- Acusativo, Dativo, Genitivo, Instrumental, Preposicional: un color propio cada uno, solo en el chip de régimen.
- Verbos con alternancia consonántica en la forma "я" (люблю, вижу, ложусь...): marcador pequeño ⚠.
- Verbos de movimiento: icono de flecha.

ORGANIZACIÓN: agrupa los verbos por bloques temáticos con una banda de color fina entre bloques, en este orden:
1. Ser, estar, tener y básicos: быть (solo futuro: буду), иметь, мочь, хотеть, уметь, знать, понимать, думать, говорить, сказать, спрашивать, отвечать, делать, работать, учиться, учить.
2. Percepción y emoción: видеть, смотреть, слышать, слушать, любить, нравиться, помнить, забывать, чувствовать, ждать, надеяться, бояться.
3. Movimiento: идти, ходить, ехать, ездить, прийти, уйти, приехать, бежать, лететь, возвращаться, выходить, входить.
4. Vida diaria: жить, спать, есть (comer), пить, готовить, мыть, одеваться, вставать, ложиться, сидеть, стоять, лежать, открывать, закрывать, начинать, заканчиваться.
5. Dar, tomar, comunicar: давать, брать, покупать, платить, помогать, звонить, писать, читать, играть, отдыхать, встречать, знакомиться, приглашать, посылать.
6. Resto de alta frecuencia hasta llegar a 100: искать, находить, терять, приносить, стоить, называться, получать, меняться, решать, объяснять, показывать, просить, жениться / выходить замуж, танцевать, петь, рисовать, гулять, путешествовать, просыпаться, умываться, выбирать, завтракать, садиться, заниматься, изучать, продавать, опаздывать, верить, переводить, становиться.

REGLAS DE CONTENIDO (importante)
- Verifica cada conjugación contra una fuente fiable (Wiktionary, Gramota.ru o OpenRussian). Si un verbo es irregular, la conjugación irregular manda sobre cualquier patrón.
- Los pares de aspecto (imperfectivo/perfectivo) van en la misma celda con una línea extra: "perf.: сказать → скажу, скажешь...".
- Los verbos con dos infinitivos de movimiento (идти/ходить, ехать/ездить) ocupan dos celdas contiguas con una etiqueta "unidireccional / multidireccional".
- Los reflexivos (-ся) muestran la forma completa (учусь, учишься, учится...).
- Ningún verbo aparece dos veces.
- No inventes formas. Si no estás seguro, marca la celda con "?" para revisión manual.

PÁGINA 3 (resumen de una hoja)
- Tabla compacta de las 2 conjugaciones regulares: 1ª conjugación (-ю/-ешь/-ет/-ем/-ете/-ют) y 2ª conjugación (-ю/-ишь/-ит/-им/-ите/-ят/-ат), con un verbo modelo de cada una (работать, говорить).
- Lista de los 10 verbos irregulares más importantes en una sola fila: быть, мочь, хотеть, есть, дать, идти, ехать, жить, спать, бежать.
- Pie de página: "Aprende el verbo CON su caso: видеть + кого, помогать + кому, говорить + с кем."

REQUISITOS
- Palabras rusas más grandes que el español; los acentos en todas las formas.
- Sin decoración innecesaria; es una hoja de consulta rápida, no un póster.
- Ningún elemento más ancho que el ancho útil de la página.
- Exporta en PDF.
```
