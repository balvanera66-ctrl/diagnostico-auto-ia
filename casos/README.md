# Casos reales

Cada archivo de esta carpeta es **un auto reparado**: qué mostraba el escáner, qué se probó y cuál fue la causa confirmada.

Para qué sirven:
- **Enseñarle a la skill** las causas típicas por marca y modelo. Lo que se repite en varios casos pasa a la skill, sobre todo a los archivos de [`marcas/`](../skill/diagnostico-auto/marcas/), donde la falla cambia de "sin verificar" a "confirmado".
- **Probar la skill**: se le da a Claude solo la parte de "antes" de un caso (síntomas, códigos y datos) y se comprueba si llega a la causa confirmada. Así se sabe si un cambio en la skill la mejora o la empeora.
  Esas pruebas están en [`skill/diagnostico-auto/evals/casos/`](../skill/diagnostico-auto/evals/casos/), una por caso. Se corren desde la raíz del repositorio con:

  ```
  claude plugin eval . --eval-dir skill/diagnostico-auto/evals --tag casos-reales --runs 1 -j 4 --no-publish
  ```

  Ojo: estos casos se usaron para escribir la skill, así que aprobarlos solo dice que no empeoró. Para medir si mejora de verdad hacen falta casos nuevos. Cada corrida consume uso (unos 9 dólares a precio de la API por las 21 pruebas, con y sin la skill).

  **Casos de prueba nuevos (`--tag casos-nuevos`):** 11 casos que a propósito **todavía no están enlazados a la skill**:
  - Honda CR-V 2007 y 2009
  - Mazda 3 2010
  - VW Jetta P0171 y P0300
  - Toyota C-HR P0172
  - Nissan Altima P0011
  - Chevrolet Cruze P0011/P0016
  - Chevrolet Impala P0455
  - Jeep Liberty P0455
  - Ford Taurus P0420

  Miden si la skill acierta con autos que no conoce. Antes de pasar alguno a `marcas/` o a la guía de códigos, corre la prueba y anota el resultado; después ya no sirve como prueba honesta.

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
