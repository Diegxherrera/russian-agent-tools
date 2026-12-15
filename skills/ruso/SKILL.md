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
2. Últimas 5 entradas de `HISTORIAL_TAREAS.md` para saber dónde se quedó.

## 3. Enruta a la skill interna

Lee y sigue al pie de la letra `skills/<nombre>/SKILL.md` del repo:

| Lo que pide | Skill |
|---|---|
| Ficha, ejercicios, práctica, deberes, material sobre un tema | `crear-ficha` |
| Entrega respuestas, pega un texto en ruso, «corrígeme» | `corregir-ficha` |
| «Apunta», «registra», «hoy he hecho…» | `registrar-sesion` |
| Prueba de nivel, «¿cómo voy?», «¿qué me falta para…?», cierre de mes | `evaluar-progreso` |

Si pide varias cosas, encadénalas en ese orden. Si no encaja en ninguna (dudas sueltas de gramática, traducción), respóndela usando `recursos/tablas-gramaticales.md` y regístrala igualmente como sesión breve.

Sin tema concreto («vamos con el ruso»): mira el **Próximo paso** de la última entrada del historial y propónlo.

## 4. Cierra siempre

1. Entrada del día en `HISTORIAL_TAREAS.md` (`registrar-sesion`), aunque la sesión haya sido corta.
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
