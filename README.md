# russian-agent-tools

Caja de herramientas en Markdown para aprender ruso de A0 a C1 con ayuda de agentes (Claude Code u otros).
Todo vive aquí: objetivos, historial, skills, plantillas, fichas y recursos.

```
russian-agent-tools/
├── OBJETIVOS.md            # Hoja de ruta A0 → C1 con IDs, casillas y fechas de repaso
├── HISTORIAL_TAREAS.md     # Log diario, dividido por años y meses
├── ERRORES.md              # Banco de errores recurrentes (veces, fechas, estado)
├── PENDIENTES.md           # Todo lo que queda abierto entre sesiones
├── METODO.md               # Cómo aprende Diego y cómo corregirle
├── CLAUDE.md               # Instrucciones para agentes (AGENTS.md apunta aquí)
├── skills/                 # Skills de agente (también en .claude/skills)
│   ├── ruso/               # Puerta de entrada global (instalar en ~/.claude/skills)
│   ├── crear-ficha/
│   ├── corregir-ficha/
│   ├── registrar-sesion/
│   ├── registrar-clase/
│   └── evaluar-progreso/
├── clases/                 # Un archivo por clase con la profesora (apuntes, vocabulario, ejercicios)
├── vocabulario/            # Vocabulario acumulado por temas → mazos de BoostRussian
├── scripts/                # exportar_boostrussian.py
├── plantillas/             # Modelos de actividad, uno por tipo de ficha
├── fichas/                 # Los "reportes": fichas generadas, por nivel y tipo
│   ├── A1/ A2/ B1/ B2/ C1/
│   │   └── gramatica/ vocabulario/ lectura/ audicion/ escritura/ conversacion/ pronunciacion/
└── recursos/               # Enlaces, tablas, índice de chuletas y prompts de Claude Design
```

## Uso rápido (Claude Code)

Instala la skill global `ruso` una vez y pide cualquier cosa de ruso desde cualquier sesión; clona/sincroniza este repo en `~/Documents/russian-agent-tools`, aplica la skill que toque y hace push:

```bash
mkdir -p ~/.claude/skills/ruso && curl -fsSL https://raw.githubusercontent.com/Diegxherrera/russian-agent-tools/main/skills/ruso/SKILL.md -o ~/.claude/skills/ruso/SKILL.md
```

Dentro del repo, además:

Abre Claude Code en esta carpeta; las skills se cargan solas desde `.claude/skills`.

- «Hazme una ficha de B1 sobre verbos de movimiento con prefijos» → `crear-ficha`
- «Corrige mis respuestas de la ficha de ayer» → `corregir-ficha`
- «Apunta la sesión de hoy: 40 min de audición» → `registrar-sesion`
- «¿Cómo voy hacia el B2?» → `evaluar-progreso`

## Convenciones

- Ruso siempre con **ё** escrita y con **acentos de intensidad** (´) en A1–B1.
- Comillas rusas «ёлочки», raya larga (—) en diálogos.
- Cada ficha cita los IDs de `OBJETIVOS.md` que trabaja (p. ej. `A2-GRA-07`).
- Cada sesión deja una entrada en `HISTORIAL_TAREAS.md`.
