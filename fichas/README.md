# Fichas

Los "reportes" del repositorio: cada ejercicio, prueba o corrección generada vive aquí, por **nivel** y **tipo**.

```
fichas/<A1|A2|B1|B2|C1>/<gramatica|vocabulario|lectura|audicion|escritura|conversacion|pronunciacion>/
```

- Nombres simples, **sin fecha** (la fecha va dentro de la ficha y en el historial): se encuentran a simple vista y se comparten tal cual.
- Ficha simple: `slug.md` (`verbos-movimiento-prefijos.md`)
- Ficha con audio/imagen/PDF: `slug/ficha.md` + `assets/`, con el PDF o audio principal llamado igual que la carpeta (`slug/assets/slug.pdf`)
- Si el nombre ya existe: amplía esa ficha si es el mismo tema; si no, un nombre más concreto (`slug-repaso`), nunca una fecha.
- Estructura: la de `plantillas/<tipo>.md`. Las crea la skill `crear-ficha` y las corrige `corregir-ficha` (añade `## Corrección AAAA-MM-DD` al final).
- El material de A0 (alfabeto, fonética inicial) va en `A1/pronunciacion/`.
