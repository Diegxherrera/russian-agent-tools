---
name: crear-ficha
description: Genera una ficha de ejercicios de ruso (gramática, vocabulario, lectura, audición, escritura, conversación o pronunciación) para un nivel A1–C1 a partir de los objetivos de OBJETIVOS.md y la plantilla del tipo, y la guarda en fichas/<NIVEL>/<tipo>/. Úsala cuando el usuario pida una ficha, ejercicios, práctica, deberes, un test o material sobre cualquier tema de ruso.
---

# Crear ficha

## 1. Fija los parámetros

Necesitas **nivel**, **tipo** y **tema u objetivos**. Si falta algo:
- Nivel: toma el nivel con más objetivos `[~]` en `OBJETIVOS.md`; si no hay, pregunta.
- Tipo: dedúcelo del tema (casos → `gramatica`, comida → `vocabulario`…).
- Tema sin objetivos: busca en `OBJETIVOS.md` los IDs que encajan (1–3 por ficha).

## 2. Lee antes de escribir

1. Los objetivos elegidos en `OBJETIVOS.md` (y los del nivel anterior que sean prerrequisito).
2. La plantilla `plantillas/<tipo>.md` — su estructura es obligatoria.
3. `ERRORES.md`: los errores `activo` relacionados con el tema son ítems de repaso obligatorios (al menos 20 % de la ficha); si sobra sitio, algún `vigilando`. Las **Trampas fijas** entran siempre que el tipo de ficha lo permita, aunque el tema sea otro (al menos un ítem de cada una). Mira también las últimas 5 entradas de `HISTORIAL_TAREAS.md` para no repetir frases de fichas recientes.
4. `METODO.md` (reconocer antes de producir, rondas mixtas con vocabulario antiguo, sin verbos que no haya estudiado) y `vocabulario/<NIVEL>.md` para usar solo léxico que ya conoce o glosarlo.
5. Para formas flexivas, `recursos/tablas-gramaticales.md`.

## 3. Reglas de contenido

- **Léxico acotado al nivel**: en A1–A2, toda palabra fuera del tema va glosada entre paréntesis en español.
- **Acentos** (U+0301) en todo el ruso de A1–B1; en B2–C1 solo en palabras nuevas. **ё** siempre.
- Gradúa: reconocimiento → producción guiada → producción libre.
- Cantidad orientativa: A1–A2 20–25 ítems, B1 25–30, B2–C1 15–20 ítems más complejos + una tarea abierta.
- Frases naturales y con contexto (nombres rusos, situaciones reales), nunca frases sueltas absurdas.
- **Solucionario** completo al final dentro de `<details>`; en tareas abiertas, un modelo de respuesta y criterios.
- Verifica cada forma rusa dos veces. Si no estás seguro de un acento o una desinencia, cambia la frase.

## 4. Assets

Si la ficha necesita audio, imagen o PDF, crea carpeta en lugar de archivo:
`fichas/<NIVEL>/<tipo>/slug/ficha.md` + `assets/`, con el PDF o audio principal llamado igual que la carpeta (`assets/slug.pdf`). Si no puedes generar el asset, deja en la ficha un bloque `> TODO asset:` describiendo exactamente qué hace falta (texto del audio incluido).

## 5. Guarda y registra

1. Ruta: `fichas/<NIVEL>/<tipo>/slug.md`: nombre simple que diga el tema, **sin fecha** (la fecha va en el campo `fecha` y en el historial), slug sin tildes. Si ya existe ese nombre, amplía la ficha si es el mismo tema o usa un nombre más concreto (`slug-repaso`), nunca una fecha.
2. Marca como `[~] (en curso desde AAAA-MM · repasar AAAA-MM-DD)` los objetivos trabajados que estuvieran `[ ]`.
3. Si la ficha no se hace en el momento, añádela a `PENDIENTES.md`.
4. Añade la ficha a la entrada de hoy en `HISTORIAL_TAREAS.md` (usa la skill `registrar-sesion`; si la entrada existe, amplíala).
5. Muestra al usuario solo el enunciado (sin solucionario) y la ruta.
