# russian-agent-tools

Caja de herramientas en Markdown para aprender ruso de A0 a C1 con ayuda de agentes (Claude Code u otros).
Todo vive aquí: objetivos, historial, skills, plantillas, fichas y recursos.

```
russian-agent-tools/
├── OBJETIVOS.md            # Hoja de ruta A0 → C1 con IDs y casillas
├── HISTORIAL_TAREAS.md     # Log diario, dividido por años y meses
├── CLAUDE.md               # Instrucciones para agentes (AGENTS.md apunta aquí)
├── skills/                 # Skills de agente (también en .claude/skills)
│   ├── crear-ficha/
│   ├── corregir-ficha/
│   ├── registrar-sesion/
│   └── evaluar-progreso/
├── plantillas/             # Modelos de actividad, uno por tipo de ficha
├── fichas/                 # Los "reportes": fichas generadas, por nivel y tipo
│   ├── A1/ A2/ B1/ B2/ C1/
│   │   └── gramatica/ vocabulario/ lectura/ audicion/ escritura/ conversacion/ pronunciacion/
└── recursos/               # Enlaces, bibliografía y tablas de consulta
```

## Uso rápido (Claude Code)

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
