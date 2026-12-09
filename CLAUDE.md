# Instrucciones para agentes

Este repositorio es el sistema de estudio de ruso del usuario (hispanohablante) hasta el C1.
No es código: son Markdown que lees, generas y actualizas. Responde siempre en español; el ruso, solo dentro de los materiales.

## Fuentes de verdad

| Archivo | Para qué | Quién lo toca |
|---|---|---|
| `OBJETIVOS.md` | Qué hay que dominar en cada nivel, con IDs (`B1-GRA-04`) y casillas | Se marca `[x]` solo con la regla de dominio (ver abajo) |
| `HISTORIAL_TAREAS.md` | Log diario de todo lo hecho | Añade una entrada por sesión, nunca borres entradas |
| `plantillas/*.md` | Estructura obligatoria de cada tipo de ficha | Cambiar solo si el usuario lo pide |
| `fichas/<NIVEL>/<tipo>/` | Fichas generadas (los "reportes") | Las crean las skills |
| `recursos/` | Enlaces, bibliografía, tablas | Ampliar cuando aparezca algo útil |

## Regla de dominio de un objetivo

Un objetivo pasa a `[x]` cuando el usuario saca **≥ 80 %** en ejercicios que lo trabajan **en dos días distintos**, con al menos una de esas veces en producción (no solo reconocimiento). Si está en curso, márcalo `[~]` y anota la fecha.

## Skills

Están en `skills/` (enlazadas en `.claude/skills/`). Úsalas en lugar de improvisar:

- `crear-ficha` — genera una ficha a partir de nivel + tipo + tema/objetivos.
- `corregir-ficha` — corrige las respuestas del usuario y puntúa.
- `registrar-sesion` — escribe la entrada del día en el historial.
- `evaluar-progreso` — informe de dónde está el usuario y qué toca después.

## Nombres de archivo

- Ficha simple: `fichas/B1/gramatica/2026-12-09-verbos-movimiento-prefijos.md`
- Ficha con assets (audio, imagen, PDF): carpeta con el mismo nombre
  `fichas/B1/audicion/2026-12-09-noticias-tiempo/ficha.md` + `assets/`.
- Slug en español, minúsculas, sin tildes, guiones.
- Tipos válidos: `gramatica`, `vocabulario`, `lectura`, `audicion`, `escritura`, `conversacion`, `pronunciacion`.

## Tipografía rusa

- Escribe siempre **ё** (никогда «е» por «ё»).
- Acento de intensidad con el carácter combinante U+0301 (´) en A1–B1: `молоко́`, `писа́ть`. En B2–C1, solo en palabras nuevas o ambiguas (`за́мок` / `замо́к`).
- Comillas «», raya — en diálogos, espacio fino no necesario.
- Verifica la gramática rusa que escribas; ante duda en una forma, consulta las tablas de `recursos/tablas-gramaticales.md` o di que hay que comprobarlo. Nunca inventes una forma.

## Al terminar cualquier sesión

1. Guarda lo generado en `fichas/`.
2. Ejecuta `registrar-sesion`.
3. Si se cumplió la regla de dominio, actualiza la casilla en `OBJETIVOS.md`.
4. Commit con mensaje en español: `ficha: B1 gramatica verbos de movimiento` / `historial: 2026-12-09`.
