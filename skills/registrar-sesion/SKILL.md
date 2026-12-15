---
name: registrar-sesion
description: Escribe o amplía la entrada del día en HISTORIAL_TAREAS.md con duración, tipo, objetivos, fichas, resultado, errores y próximo paso, bajo el año y mes correctos, y cierra el resumen mensual. Úsala al final de cada sesión de estudio o cuando el usuario diga «apunta», «registra», «anota lo de hoy».
---

# Registrar sesión

1. Obtén la fecha real con `date +%F` y el día de la semana en español.
2. En `HISTORIAL_TAREAS.md`, localiza `## <año>` y `### <Mes>`; créalos si faltan, respetando el orden cronológico.
3. Si ya existe `#### AAAA-MM-DD`, **amplía** esa entrada (suma duraciones, añade fichas y objetivos); si no, créala al final del mes con el formato de la cabecera del archivo.
4. Rellena todos los campos. Lo que no sepas, pregúntalo una vez en bloque (duración, sensaciones); si el usuario no responde, pon `—`.
5. **Hecho** debe ser pormenorizado: qué recursos, qué páginas/minutos, qué se practicó exactamente.
6. Enlaza las fichas con ruta relativa.
7. **Próximo paso**: concreto y accionable (p. ej. «ficha de refuerzo de genitivo plural con vocal móvil»).
8. Si es el último día del mes o empieza uno nuevo, rellena la fila del mes en **Resumen mensual** contando las entradas del mes.
9. Nunca borres entradas antiguas; para corregir, añade `> Corrección AAAA-MM-DD: …` debajo.

## Además del historial

10. **`ERRORES.md`:** por cada error de la sesión, busca si ya hay fila. Si la hay, suma 1 a «Veces», pon la fecha en «Última» y el estado en `activo` (si estaba `superado`, añade una línea en «Recaídas»). Si no, crea la fila con el siguiente ID. Pasa a `vigilando` las filas `activo` cuya «Última» tenga más de 14 días, y a `superado` las que lleven 3 sesiones seguidas sin aparecer donde podían aparecer.
11. **`PENDIENTES.md`:** añade lo que quede abierto (ejercicios a medias, redacciones, materiales) con la fecha de hoy, y cierra con `[x] (alta → hoy)` lo terminado, moviéndolo a «Hecho».
12. **`OBJETIVOS.md`:** en cada objetivo trabajado, deja `[~] (en curso desde AAAA-MM · repasar AAAA-MM-DD)` con repaso = hoy + 7 días si el resultado fue ≥ 80 %, u hoy + 3 días si no. Aplica la regla de dominio de `CLAUDE.md` para pasar a `[x] (dominado AAAA-MM-DD)`.
13. **`vocabulario/<NIVEL>.md`:** añade las palabras nuevas al tema que corresponda (sin duplicar; si ya está, amplía las notas).
