---
name: ruso
description: Puerta de entrada al sistema de estudio de ruso de Diego (repositorio russian-agent-tools). Úsala SIEMPRE que pida algo de ruso desde cualquier sesión o carpeta, aunque no nombre la skill — ficha, ejercicios, deberes, prueba de nivel, «corrígeme» un texto en ruso, apuntar la sesión de estudio, «¿cómo voy?», vocabulario, verbos de movimiento, casos, ТРКИ, o «vamos con el ruso». Sincroniza el repositorio, aplica la skill interna que toque y sube los cambios a GitHub.
---

# Ruso — puerta de entrada

## 1. Ubica y sincroniza el repositorio

El repositorio `Diegxherrera/russian-agent-tools` es **privado**: hace falta acceso autenticado a GitHub para clonarlo y para hacer push. Según dónde corra la sesión:

**A. En el Mac de Diego (una shell con su Git):** ruta `~/Documents/russian-agent-tools` (si el usuario indica otra, úsala).

```bash
REPO=~/Documents/russian-agent-tools
if [ -d "$REPO/.git" ]; then git -C "$REPO" pull --ff-only; else gh repo clone Diegxherrera/russian-agent-tools "$REPO"; fi
```

**Siempre local primero, GitHub después.** Si la sesión está en la nube pero conectada al Mac de Diego (herramientas del dispositivo: shell en sus carpetas), trabaja en su copia `~/Documents/russian-agent-tools`: `pull` allí, cambios allí, commit allí, y solo después sube a GitHub. Si desde esa shell no hay credenciales de GitHub, haz el commit en el Mac, empaquétalo con `git bundle create .git/x.bundle origin/main..HEAD`, tráelo a la nube, haz `git fetch` del bundle y `push` desde allí (el commit es el mismo); luego borra el bundle y deja el Mac sincronizado. Usa la opción B solo si el Mac no está conectado, y avisa a Diego de que tendrá que hacer `git pull`.

**B. En una sesión en la nube (web o móvil) sin esa carpeta:** si existe la herramienta para añadir repositorios a la sesión (`add_repo`), añade `Diegxherrera/russian-agent-tools` con acceso de escritura (`push`), clónalo con el comando que devuelva y trabaja en ese clon. Si no existe, intenta `gh repo clone Diegxherrera/russian-agent-tools`.

- Si el clon o el `pull` fallan por autenticación (404, 403, «Repository not found»), no es que no exista: falta acceso. Pide a Diego que ejecute `gh auth login` en su Mac o que conecte GitHub en Ajustes → Conectores de la app, y sigue con lo que se pueda hacer sin el repo, guardando lo hecho para registrarlo después.
- Si `pull` falla por cambios locales, **no los descartes**: enséñale al usuario `git status` y pregunta.
- Si la sesión no está ya en esa carpeta, muévete a ella (herramienta de cambio de directorio si existe) o trabaja con rutas absolutas.

## 2. Lee el contexto

1. `AGENTS.md` del repo (reglas, tipografía rusa, regla de dominio).
2. `METODO.md`: cómo hay que enseñar y corregir a Diego.
3. Últimas 5 entradas de `HISTORIAL_TAREAS.md` para saber dónde se quedó.
4. `ERRORES.md`: filas en estado `activo` (y `vigilando` si la sesión es de repaso) y la sección **Trampas fijas**, que se cuela en cualquier práctica (drills, traducciones, rondas mixtas), aunque la sesión sea de otro tema.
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
- El repositorio es **privado**, pero es material de estudio: nada de contraseñas, tokens, direcciones, teléfonos ni datos personales ajenos al ruso. Nombrar a la profesora o a compañeros de práctica está bien.
- No inventes formas rusas; ante duda, compruébalo o cambia la frase.
- **Nombres sin fecha.** Fichas, carpetas y PDF con nombre simple que diga el tema (`fichas/B1/gramatica/preposiciones-y-sus-casos/` con `assets/preposiciones-y-sus-casos.pdf`), para encontrarlos y compartirlos tal cual. La fecha va dentro de la ficha y en el historial. Detalle en `AGENTS.md`, «Nombres de archivo».

## Instalación

Esta skill vive en `skills/ruso/` del repo. Como el repo es privado, no se puede descargar con `curl` desde `raw.githubusercontent.com`: se instala desde el clon local.

**En el Mac** (enlace simbólico: cada `pull` del repo actualiza la skill sola):

```bash
gh auth status || gh auth login        # una vez, para poder clonar el repo privado
[ -d ~/Documents/russian-agent-tools/.git ] || gh repo clone Diegxherrera/russian-agent-tools ~/Documents/russian-agent-tools
SKILLS=<carpeta de skills del agente>
mkdir -p "$SKILLS" && ln -sfn ~/Documents/russian-agent-tools/skills/ruso "$SKILLS/ruso"
```

**Chats en la web, el escritorio o el móvil:** guarda este `SKILL.md` como skill de la cuenta. Esa copia no se actualiza sola: cuando cambie este archivo, vuelve a guardarla. Necesita GitHub conectado en la app para poder añadir el repo a la sesión (paso 1.B).
