# Fallas típicas por marca

Un archivo por marca (`chevrolet.md`, `nissan.md`…) con las fallas que más se repiten en sus modelos.

## Para qué sirven y para qué no

Estos archivos **ordenan las sospechas**: si una falla es típica de ese modelo, sube en la lista de causas. **No reemplazan las pruebas.** Cada falla se confirma con los datos del auto antes de cambiar una pieza.

## Estado de cada falla

- **Sin verificar**: conocimiento general de taller, todavía sin casos del proyecto que lo respalden.
- **Confirmado**: hay al menos un caso en [`casos/`](../../../casos/) que lo respalda. Enlaza el caso.

Cuando llegue un caso que confirme una falla, cambia su estado y agrega el enlace. Si un caso la contradice, corrígela.

## Formato

```markdown
## Modelo (años, motor)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171 | Mangueras de vacío resecas | Spray de limpiador con el motor en ralentí: si las rpm cambian, ahí está la fuga | Sin verificar |

**Notas del modelo:** particularidades que cambian el diagnóstico (por ejemplo, si usa sensor MAP en lugar de MAF).
```

Escribe solo lo que hayas visto repetirse o venga de una fuente confiable (manual de taller, boletín técnico). Si dudas de un dato, no lo pongas: un dato falso aquí hace que alguien gaste en la pieza equivocada.
