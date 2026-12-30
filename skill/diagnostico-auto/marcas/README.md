# Fallas típicas por marca

Un archivo por marca (`chevrolet.md`, `nissan.md`…) con las fallas que más se repiten en sus modelos.

## Para qué sirven y para qué no

Estos archivos **ordenan las sospechas**: si una falla es típica de ese modelo, sube en la lista de causas. **No reemplazan las pruebas.** Cada falla se confirma con los datos del auto antes de cambiar una pieza.

## Estado de cada falla

- **Sin verificar**: conocimiento general de taller, todavía sin casos del proyecto que lo respalden.
- **Fuente oficial**: respaldado por un llamado a revisión **[F4]** o un boletín del fabricante **[F20]** publicados por la NHTSA, o por una autoridad de otro país (Profeco **[F28]**, Australia **[F29]**, **[F30]**). Cita el número.
- **Confirmado**: hay al menos un caso en [`casos/`](../../../casos/) que lo respalda. Enlaza el caso.

Cuando llegue un caso que confirme una falla, cambia su estado y agrega el enlace. Si un caso la contradice, corrígela.

## Formato

```markdown
## Modelo (años, motor)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171 | Mangueras de vacío resecas | Spray de limpiador con el motor en ralentí: si las rpm cambian, ahí está la fuga | Sin verificar |

**Notas del modelo:** particularidades que cambian el diagnóstico (por ejemplo, si usa sensor MAP en lugar de MAF).

**Llamados a revisión [F4]** (solo los que sirven para diagnosticar: motor, combustible, transmisión, eléctrico, y los de seguridad):

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|

**Quejas de dueños [F5]:** total y los sistemas con más quejas. Una queja no es una falla confirmada.
```

## Datos de la NHTSA

Los llamados a revisión **[F4]** y las quejas **[F5]** salen de la API pública de la NHTSA. Para un modelo nuevo:

```bash
python herramientas/nhtsa_resumen.py toyota corolla 2012 2019
```

El script lista los llamados (con número de campaña, componente y resumen) y cuenta las quejas por sistema.

Para los **boletines del fabricante [F20]** (boletines técnicos y extensiones de garantía):

```bash
python herramientas/nhtsa_boletines.py toyota corolla 2012 2019
```

La primera vez descarga unos 27 MB de la NHTSA (en `nhtsa_descargas/`, fuera de git) y muestra los boletines que mencionan códigos de falla, garantías o fallas de motor y transmisión. Elige solo los que sirven para diagnosticar y resúmelos con tus palabras.

Ten en cuenta:

- Los datos de la NHTSA son del **mercado de EE. UU.**: la versión latinoamericana de un modelo puede tener otro motor u otro equipo. Si no estás seguro de que coincidan, dilo en las notas del modelo.
- Un llamado a revisión aplica solo a ciertos números de serie. El dueño lo confirma con su VIN en la agencia (o en <https://www.nhtsa.gov/recalls> si el auto es de EE. UU.).

Escribe solo lo que hayas visto repetirse o venga de una fuente confiable (manual de taller, boletín técnico). Si dudas de un dato, no lo pongas: un dato falso aquí hace que alguien gaste en la pieza equivocada.
