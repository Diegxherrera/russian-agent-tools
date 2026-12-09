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
