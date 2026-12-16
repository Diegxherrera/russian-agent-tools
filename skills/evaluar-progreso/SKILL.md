---
name: evaluar-progreso
description: Evalúa el nivel de ruso del usuario frente a OBJETIVOS.md y HISTORIAL_TAREAS.md, o hace una prueba de nivel inicial, y devuelve un informe con porcentaje por nivel y área, puntos débiles y plan de las próximas sesiones. Úsala cuando pregunte «¿cómo voy?», «¿qué me falta para B1?», «hazme una prueba de nivel» o al cerrar un mes.
---

# Evaluar progreso

## Modo A — Prueba de nivel (si `OBJETIVOS.md` no tiene ninguna casilla marcada o el usuario la pide)

1. Prueba escalonada de ~40 ítems: 8 por nivel A1→C1, mezclando gramática, léxico y una lectura corta por nivel. Para en cuanto falle ≥ 5 de 8 en un nivel.
2. Añade una tarea de producción: escribir 5–8 frases sobre sí mismo y, si es posible, una grabación o conversación breve.
3. Corrige (criterios de la skill `corregir-ficha`).
4. Marca `[x]` los objetivos de los niveles superados con holgura y `[~]` los del nivel frontera que acierta parcialmente. Anota `(prueba de nivel AAAA-MM-DD)`.
5. Guarda la prueba como ficha en `fichas/<NIVEL-frontera>/gramatica/prueba-de-nivel.md` (sin fecha en el nombre; si ya hay una, `prueba-de-nivel-2.md`).

## Modo B — Informe de progreso

1. Cuenta en `OBJETIVOS.md`, por nivel y por área, `[x]`, `[~]` y `[ ]`.
2. Lee el historial del periodo (por defecto, último mes): horas, sesiones, fichas y resultados medios. Los errores repetidos salen de `ERRORES.md` (filas `activo` y su columna «Veces»), y lo abierto, de `PENDIENTES.md`.
3. Compara con las metas de volumen de la sección 0.3 de `OBJETIVOS.md`.
4. Entrega en el chat:

```
Nivel actual: A2 (68 % completado) — siguiente hito: A2-HITO-01
Por área: GRA 70 % · LEX 60 % · LEC 80 % · AUD 50 % · ESC 65 % · ORA 40 %
Horas último mes: 18 h (meta orientativa: …)
Puntos débiles: genitivo plural (5 errores), verbos de movimiento con prefijo…
Plan próximas 2 semanas: 1) … 2) … 3) …
```

5. Registra el informe resumido en la entrada de hoy del historial (skill `registrar-sesion`).
6. Revisa el banco de errores: pasa a `vigilando` o `superado` lo que corresponda según las reglas de `ERRORES.md`.
