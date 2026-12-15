---
name: registrar-clase
description: Guarda una clase con la profesora (apuntes, vocabulario y ejercicios que Diego pega o fotografía) en clases/AAAA-MM-DD-urok-NN.md, extrae el vocabulario a vocabulario/, enlaza la clase en el historial y deja lo pendiente en PENDIENTES.md. Úsala cuando pegue material de una lección («Урок 26», «clase de hoy», «esto hicimos hoy», «apunta todo esto») o una foto de la libreta de clase.
---

# Registrar clase

## 1. Identifica la clase

- Número de lección (Урок NN) y fecha. Si no los dice, toma la fecha de hoy (`date +%F`) y el siguiente número a la última fila del índice de `clases/README.md`; si hay duda, pregúntalo una vez.
- Si ya existe `clases/AAAA-MM-DD-urok-NN.md`, amplíalo en lugar de crear otro.

## 2. Escribe el archivo de la clase

Ruta `clases/AAAA-MM-DD-urok-NN.md`, con este orden:

```markdown
---
nivel: A1
tipo: clase
urok: NN
objetivos: [IDs de OBJETIVOS.md que trabaja]
fecha: AAAA-MM-DD
---

# Урок NN — Tema en español

## Conceptos        ← los apuntes de Diego, ordenados y corregidos (tablas, ejemplos con acento)
## Vocabulario      ← palabras de la clase, con acento y género o rección
## Ejercicios       ← enunciados y respuestas de Diego tal cual
## Corrección AAAA-MM-DD   ← si hay respuestas: aplica la skill corregir-ficha
## Pendiente        ← lo que quede sin hacer
```

- Copia los apuntes y respuestas de Diego **tal cual** en «Ejercicios»; las correcciones van aparte.
- Si sus apuntes tienen un error (significado, ortografía, regla), corrígelo en «Conceptos» y anótalo en una lista «Notas de la corrección».
- Acentos (U+0301) y ё en todo el ruso que escribas tú, como dice `CLAUDE.md`.

## 3. Actualiza el resto

1. Añade la fila al índice de `clases/README.md`.
2. Vocabulario nuevo → `vocabulario/<NIVEL>.md`, en el tema que toque (`clase` = `UNN`), sin duplicar.
3. Ejercicios sin hacer → `PENDIENTES.md` (sección «Prioridad» si son de la última clase).
4. Errores de la corrección → `ERRORES.md` (lo hace `registrar-sesion`).
5. Entrada del día en `HISTORIAL_TAREAS.md` con la skill `registrar-sesion`, enlazando la clase en «Fichas».
6. Commit: `clase: Урок NN tema (AAAA-MM-DD)`.

## 4. Al usuario

Resultado de la corrección si la hubo, lo que queda pendiente y la ruta del archivo. Nada más.
