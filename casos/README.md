# Casos reales

Cada archivo de esta carpeta es **un auto reparado**: qué mostraba el escáner, qué se probó y cuál fue la causa confirmada.

Para qué sirven:
- **Enseñarle a la skill** las causas típicas por marca y modelo. Lo que se repite en varios casos pasa a la skill, sobre todo a los archivos de [`marcas/`](../skill/diagnostico-auto/marcas/), donde la falla cambia de "sin verificar" a "confirmado".
- **Probar la skill**: se le da a Claude solo la parte de "antes" de un caso (síntomas, códigos y datos) y se comprueba si llega a la causa confirmada. Así se sabe si un cambio en la skill la mejora o la empeora.

## Cómo agregar un caso

**Sin saber git:** abre un *issue* con la plantilla [**Compartir un caso real**](https://github.com/balvanera66-ctrl/diagnostico-auto-ia/issues/new?template=compartir-caso.yml) y completa el formulario. Alguien lo pasa a esta carpeta.

**Con git:**
1. Copia [`_plantilla.md`](_plantilla.md) con el nombre `marca-modelo-año-codigo.md`, en minúsculas y con guiones. Por ejemplo: `chevrolet-aveo-2012-p0171.md`. Si no hubo código, usa el síntoma: `nissan-tsuru-2015-ralenti-inestable.md`.
2. Complétala y abre un *pull request* (ver [CONTRIBUTING.md](../CONTRIBUTING.md)).

## Reglas

- **Solo casos con la causa confirmada.** La falla se fue después de la reparación y los códigos no volvieron. Un "creo que era…" todavía no es un caso, pero puedes contarlo en un *issue* para pedir ayuda.
- **Lo que no era también cuenta.** Si se cambiaron piezas que no resolvieron nada, anótalo: evita que otros gasten en lo mismo.
- **Copia los datos tal como salieron**, con sus unidades y en qué condiciones se tomaron (motor frío o caliente, ralentí o 2500 rpm). Un dato sin condiciones sirve poco.
- **Casos tomados de videos públicos:** en *Fuente* van el canal, el título y el enlace. En *Verificación* se dice lo que el video muestra: si se ve la prueba después de la reparación o solo la falla ubicada (con humo, agua, burbujas o la pieza a la vista). Se resume con palabras propias, sin copiar la transcripción.
- **Nada de datos personales:** sin VIN completo (con los primeros 10 caracteres alcanza), patentes ni nombres.
