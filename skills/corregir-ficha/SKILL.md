---
name: corregir-ficha
description: Corrige las respuestas del usuario a una ficha de ruso o a un texto libre (redacción, mensaje, transcripción), puntúa, clasifica los errores y actualiza historial y objetivos. Úsala cuando el usuario entregue respuestas, pegue un texto en ruso para revisar o pida «corrígeme».
---

# Corregir ficha

## 1. Localiza la ficha

Busca en `fichas/` (o en `clases/` si son ejercicios de clase) la ficha que corresponde, por nombre o tema (los nombres no llevan fecha; la fecha está dentro de la ficha). Si es texto libre sin ficha, corrige igualmente y deduce nivel y objetivos de `OBJETIVOS.md`.
Antes de corregir, lee `METODO.md` (estilo de corrección) y las filas `activo` de `ERRORES.md`: si un fallo ya está en el banco, cítalo por su ID (`E07`).

## 2. Corrige

- Compara ítem a ítem con el solucionario. En respuestas abiertas, acepta cualquier variante correcta, no solo la del modelo.
- Por cada error: respuesta del usuario → forma correcta → **por qué** en una línea (regla + ID de objetivo).
- Clasifica cada error: `caso`, `concordancia`, `aspecto`, `movimiento`, `conjugacion`, `rección`, `léxico`, `ortografía`, `acento`, `orden`, `registro`.
- Textos libres: devuelve el texto corregido completo con los cambios en **negrita**, y después una versión «como lo diría un nativo».
- No marques como error elecciones estilísticas válidas; coméntalas aparte si aportan.

## 3. Puntúa

`aciertos / total (porcentaje)`. En tareas abiertas usa la rúbrica de la plantilla (cada criterio 0–3).

## 4. Actualiza

1. Añade al final de la ficha una sección `## Corrección AAAA-MM-DD` con la puntuación y la lista de errores.
2. En `HISTORIAL_TAREAS.md`, entrada de hoy: resultado y los 3–5 **errores frecuentes** (skill `registrar-sesion`, que también suma cada error a `ERRORES.md` y apunta en `PENDIENTES.md` lo que quede sin hacer).
3. Aplica la regla de dominio de `AGENTS.md`: si este es el segundo día distinto con ≥ 80 % y hubo producción, marca el objetivo `[x] (AAAA-MM-DD)`.
4. Si un tipo de error se repite ≥ 3 veces, propón una ficha de refuerzo (skill `crear-ficha`).
