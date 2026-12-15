---
name: ruso
description: Puerta de entrada al sistema de estudio de ruso de Diego (repositorio russian-agent-tools). Úsala SIEMPRE que pida algo de ruso desde cualquier sesión o carpeta, aunque no nombre la skill — ficha, ejercicios, deberes, prueba de nivel, «corrígeme» un texto en ruso, apuntar la sesión de estudio, «¿cómo voy?», vocabulario, verbos de movimiento, casos, ТРКИ, o «vamos con el ruso». Sincroniza el repositorio, aplica la skill interna que toque y sube los cambios a GitHub.
---

# Ruso — puerta de entrada

## 1. Ubica y sincroniza el repositorio

Ruta por defecto: `~/Documents/russian-agent-tools` (si el usuario indica otra, úsala).

```bash
REPO=~/Documents/russian-agent-tools
if [ -d "$REPO/.git" ]; then git -C "$REPO" pull --ff-only; else gh repo clone Diegxherrera/russian-agent-tools "$REPO"; fi
```

- Si `pull` falla por cambios locales, **no los descartes**: enséñale al usuario `git status` y pregunta.
- Si la sesión no está ya en esa carpeta, muévete a ella (herramienta de cambio de directorio si existe) o trabaja con rutas absolutas.

## 2. Lee el contexto

1. `CLAUDE.md` del repo (reglas, tipografía rusa, regla de dominio).
2. `METODO.md`: cómo hay que enseñar y corregir a Diego.
3. Últimas 5 entradas de `HISTORIAL_TAREAS.md` para saber dónde se quedó.
4. `ERRORES.md`: filas en estado `activo` (y `vigilando` si la sesión es de repaso).
5. `PENDIENTES.md`: sección «Prioridad» y lo más antiguo sin cerrar.
6. `OBJETIVOS.md`: objetivos `[~]` con fecha de **repasar** igual o anterior a hoy (`grep -n 'repasar' OBJETIVOS.md`).

## 3. Enruta a la skill interna

Lee y sigue al pie de la letra `skills/<nombre>/SKILL.md` del repo:

| Lo que pide | Skill |
|---|---|
| Ficha, ejercicios, práctica, deberes, material sobre un tema | `crear-ficha` |
| Entrega respuestas, pega un texto en ruso, «corrígeme» | `corregir-ficha` |
| «Apunta», «registra», «hoy he hecho…» | `registrar-sesion` |
| Prueba de nivel, «¿cómo voy?», «¿qué me falta para…?», cierre de mes | `evaluar-progreso` |
| Pega apuntes o ejercicios de una clase con la profesora («Урок 26», «clase de hoy») | `registrar-clase` (y `corregir-ficha` si trae respuestas) |
| «Pásame el vocabulario a BoostRussian», «exporta el mazo» | `python3 scripts/exportar_boostrussian.py` (ver `vocabulario/README.md`) |

Si pide varias cosas, encadénalas en ese orden. Si no encaja en ninguna (dudas sueltas de gramática, traducción), respóndela usando `recursos/tablas-gramaticales.md` y regístrala igualmente como sesión breve.

Sin tema concreto («vamos con el ruso», «¿qué repasamos?»): propón, en este orden, (1) los objetivos con repaso vencido, (2) los errores `activo`, (3) la sección «Prioridad» de `PENDIENTES.md` y (4) el **Próximo paso** de la última entrada. Preséntalo como tabla con tiempos antes de empezar.

## 4. Cierra siempre

1. Entrada del día en `HISTORIAL_TAREAS.md` (`registrar-sesion`), aunque la sesión haya sido corta. Esa skill actualiza también `ERRORES.md`, `PENDIENTES.md`, las fechas de repaso de `OBJETIVOS.md` y `vocabulario/`.
2. Commit y push:

```bash
git -C "$REPO" add -A
git -C "$REPO" commit -m "<tipo>: <nivel> <tema> (AAAA-MM-DD)"
git -C "$REPO" push
```

Mensajes: `ficha: B1 gramatica verbos de movimiento (2026-12-15)`, `correccion: …`, `historial: 2026-12-15`, `progreso: informe diciembre`.

3. Al usuario: el enunciado o el resultado, la ruta de la ficha y el próximo paso. Nunca le enseñes el solucionario antes de que responda.

## Reglas

- Responde en español; el ruso solo dentro del material, con **ё** y acentos (A1–B1).
- El repositorio es **público**: no guardes en él datos personales que no sean del estudio (direcciones, teléfonos, nombres de terceros).
- No inventes formas rusas; ante duda, compruébalo o cambia la frase.

## Instalación

Esta skill vive en `skills/ruso/` del repo. Para usarla desde cualquier sesión:

```bash
mkdir -p ~/.claude/skills/ruso && cp ~/Documents/russian-agent-tools/skills/ruso/SKILL.md ~/.claude/skills/ruso/
```
