# Instrucciones para agentes

Este repositorio es el sistema de estudio de ruso del usuario (hispanohablante) hasta el C1.
No es código: son Markdown que lees, generas y actualizas. Responde siempre en español; el ruso, solo dentro de los materiales.

## Fuentes de verdad

| Archivo | Para qué | Quién lo toca |
|---|---|---|
| `OBJETIVOS.md` | Qué hay que dominar en cada nivel, con IDs (`B1-GRA-04`) y casillas | Se marca `[x]` solo con la regla de dominio (ver abajo) |
| `HISTORIAL_TAREAS.md` | Log diario de todo lo hecho | Añade una entrada por sesión, nunca borres entradas |
| `ERRORES.md` | Banco de errores recurrentes con veces, fechas y estado | Lo actualizan `corregir-ficha` y `registrar-sesion`; nunca se borran filas |
| `PENDIENTES.md` | Todo lo que queda abierto entre sesiones | Se añade con fecha; lo cerrado se marca `[x]` y baja a «Hecho» |
| `METODO.md` | Cómo aprende Diego y cómo corregirle | Léelo antes de preparar o corregir; amplíalo cuando algo funcione o falle claramente |
| `clases/` | Un archivo por clase con la profesora: apuntes, vocabulario, ejercicios, corrección | Lo crea `registrar-clase` |
| `vocabulario/<NIVEL>.md` | Vocabulario acumulado por temas; fuente de los mazos de BoostRussian | Lo amplían `registrar-clase` y `registrar-sesion`; se exporta con `scripts/exportar_boostrussian.py` |
| `plantillas/*.md` | Estructura obligatoria de cada tipo de ficha | Cambiar solo si el usuario lo pide |
| `fichas/<NIVEL>/<tipo>/` | Fichas generadas (los "reportes") | Las crean las skills |
| `recursos/requisitos/` | Qué hay que dominar exactamente en A2 y B1: umbrales, reglas, criterios y diagnóstico, con fuentes | Léelo al crear fichas o evaluar esos niveles; cambia un dato oficial solo con fuente |
| `recursos/` | Enlaces, bibliografía, tablas, índice de chuletas (`cheatsheets.md`) y prompts de diseño (`prompts/`) | Ampliar cuando aparezca algo útil; guarda cada prompt nuevo en `prompts/` |

## Regla de dominio de un objetivo

Un objetivo pasa a `[x]` cuando el usuario saca **≥ 80 %** en ejercicios que lo trabajan **en dos días distintos**, con al menos una de esas veces en producción (no solo reconocimiento). Si está en curso, márcalo `[~]` con su fecha de repaso: `(en curso desde AAAA-MM · repasar AAAA-MM-DD)`. Tras cada sesión que lo trabaja, el repaso pasa a hoy + 7 días si sacó ≥ 80 %, u hoy + 3 días si no. Un acierto con la tabla delante no cuenta.

## Skills

Están en `skills/`. Úsalas en lugar de improvisar:

- `crear-ficha` — genera una ficha a partir de nivel + tipo + tema/objetivos.
- `corregir-ficha` — corrige las respuestas del usuario y puntúa.
- `registrar-sesion` — escribe la entrada del día en el historial.
- `evaluar-progreso` — informe de dónde está el usuario y qué toca después.
- `registrar-clase` — guarda en `clases/` el material de una clase con la profesora y reparte vocabulario y pendientes.
- `ruso` — puerta de entrada desde cualquier sesión: sincroniza, lee el contexto (historial, errores activos, pendientes, repasos vencidos) y enruta.

## Nombres de archivo

Nombres simples, **sin fecha**: el nombre dice qué es, para que se encuentre a simple vista y se pueda compartir tal cual. La fecha va dentro de la ficha (campo `fecha`) y en `HISTORIAL_TAREAS.md`, nunca en el nombre.

- Ficha simple: `fichas/B1/gramatica/verbos-movimiento-prefijos.md`
- Ficha con assets (audio, imagen, PDF): carpeta con el mismo nombre
  `fichas/B1/audicion/noticias-tiempo/ficha.md` + `assets/`. El PDF o el audio principal se llama igual que la carpeta (`assets/noticias-tiempo.pdf`), para poder mandarlo sin renombrarlo.
- Si ya existe una ficha con ese nombre: amplíala si es el mismo tema; si es otra, usa un nombre más concreto (`verbos-movimiento-prefijos-repaso`), nunca una fecha.
- Slug en español, minúsculas, sin tildes, guiones.
- Tipos válidos: `gramatica`, `vocabulario`, `lectura`, `audicion`, `escritura`, `conversacion`, `pronunciacion`.

## Tipografía rusa

- Escribe siempre **ё** (никогда «е» por «ё»).
- Acento de intensidad con el carácter combinante U+0301 (´) en A1–B1: `молоко́`, `писа́ть`. En B2–C1, solo en palabras nuevas o ambiguas (`за́мок` / `замо́к`).
- Comillas «», raya — en diálogos, espacio fino no necesario.
- Verifica la gramática rusa que escribas; ante duda en una forma, consulta las tablas de `recursos/tablas-gramaticales.md` o di que hay que comprobarlo. Nunca inventes una forma.

## Al terminar cualquier sesión

1. Guarda lo generado en `fichas/` (o en `clases/` si es material de clase).
2. Ejecuta `registrar-sesion`: historial, `ERRORES.md`, `PENDIENTES.md`, fechas de repaso en `OBJETIVOS.md` y vocabulario nuevo.
3. Si se cumplió la regla de dominio, actualiza la casilla en `OBJETIVOS.md`.
4. Commit con mensaje en español: `ficha: B1 gramatica verbos de movimiento` / `clase: Урок 25 preposiciones` / `historial: 2026-12-09`.
