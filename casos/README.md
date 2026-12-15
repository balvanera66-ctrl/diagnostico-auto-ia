# Casos reales

Cada archivo de esta carpeta es **un auto reparado**: qué mostraba el escáner, qué se probó y cuál fue la causa confirmada.

Para qué sirven:
- **Enseñarle a la skill** las causas típicas por marca y modelo. Lo que se repite en varios casos pasa a la skill, sobre todo a los archivos de [`marcas/`](../skill/diagnostico-auto/marcas/), donde la falla cambia de "sin verificar" a "confirmado".
- **Probar la skill**: se le da a Claude solo la parte de "antes" de un caso (síntomas, códigos y datos) y se comprueba si llega a la causa confirmada. Así se sabe si un cambio en la skill la mejora o la empeora.
  Esas pruebas están en [`evals/casos/`](../evals/casos/), una por caso. Se corren desde la raíz del repositorio con:

  ```
  claude plugin eval . --tag casos-reales --runs 1 -j 4 --no-publish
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

  **Resultado de la prueba honesta (6 de diciembre de 2026, Claude Code 2.1.330, una corrida por caso, $4.43):**
  - Con la skill aprobó 10 de 11; sin la skill, 9 de 11.
  - Solo el **Toyota C-HR P0172** mostró diferencia: 3 de 3 criterios con la skill y 1 de 3 sin ella.
  - El **Mazda 3 P0171** falló igual con y sin la skill (2 de 3). Las dos respuestas dijeron que el voltaje del MAF no alcanzaba para culpar al sensor, y pusieron la fuga de vacío antes que el MAF sucio, que era la causa confirmada.
  - Los otros 9 casos aprobaron con y sin la skill, así que no muestran si la skill ayuda.

  Desde esta corrida, estos 11 casos ya pueden pasar a la skill.

  **Segunda tanda (`--tag casos-nuevos-2`):** 5 casos que **todavía no están enlazados a la skill**:
  - Mitsubishi Eclipse Cross 2018 P0171
  - Mitsubishi Montero 3.8 P0171/P0174
  - Suzuki Swift 2008 P0130
  - Suzuki Swift diésel P0697
  - Chevrolet Silverado 2019 diésel P2463

  Igual que la primera tanda: primero se corre la prueba y se anota el resultado, y después se pasan a `marcas/`.

  **Resultado de la prueba honesta (6 de diciembre de 2026, una corrida por caso, $2.01):**
  - Con la skill y sin ella aprobaron 4 de 5. La skill no marcó diferencia en ninguno.
  - Los dos Mitsubishi, los dos Suzuki (incluido el P0130 que en realidad era una fuga de vacío) y el DPF de la Silverado: Claude llegó a la causa confirmada con y sin la skill.
  - La **Silverado P2463** falló un criterio en los dos brazos. Las dos respuestas pusieron el DPF tapado por el ralentí como causa principal y no culparon al turbo, pero explicaron el P0299 por la contrapresión del filtro y no por la computadora limitando la potencia, que es lo que pedía el criterio. El criterio quedó demasiado estrecho; no se cambió después de ver el resultado.

  Desde esta corrida, estos 5 casos ya pueden pasar a la skill.

  **Tercera tanda (`--tag casos-nuevos-3`):** 4 casos que **todavía no están enlazados a la skill**. Son las primeras de Renault y Seat, y el primer "no arranca" con el auto identificado:
  - Seat Ibiza 2007, no acelera (pedal del acelerador)
  - Seat Ibiza 2012 P1545/P0123/P0223
  - Renault Duster 2013, sensor de árbol de levas
  - Renault Logan, gira pero no arranca

  El del Seat Ibiza 2012 no muestra el auto reparado, solo la falla ubicada (ver el caso). Igual que las otras tandas: primero se corre la prueba y se anota el resultado, y después se pasan a `marcas/`.

  **Resultado de la prueba honesta (9 de diciembre de 2026, una corrida por caso, $1.84):**
  - Con la skill y sin ella aprobaron 2 de 4. En promedio, la skill no marcó diferencia.
  - **Renault Duster:** con la skill, 3 de 3; sin ella, 2 de 3. La respuesta sin la skill no pidió ver la señal del sensor de levas con osciloscopio.
  - **Seat Ibiza 2012:** 3 de 3 en los dos brazos. Las dos respuestas pidieron medir la masa y el mando en el conector en lugar de cambiar otra vez el cuerpo.
  - **Seat Ibiza 2007:** con la skill, 2 de 3; sin ella, 3 de 3. La respuesta con la skill pidió medir la masa en el pedal, pero no consideró una falla dentro de la computadora: solo sugirió revisar si le entró anticongelante al conector.
  - **Renault Logan:** 2 de 3 en los dos brazos. Las dos respuestas pusieron la computadora como último paso, después del sensor de cigüeñal y los relés, y ninguna tomó como pista que no dejara borrar los códigos (la de sin la skill dijo que eso es normal si la falla sigue). No se cambió ningún criterio después de ver el resultado.

  Desde esta corrida, estos 4 casos ya pueden pasar a la skill. Lo que le falta a la skill es lo que muestran el Logan y el Ibiza 2007: si con el cableado bueno falta una masa o un mando de la computadora, la culpable puede ser la computadora, y en algunas marcas (Renault) una computadora que no deja borrar códigos puede estar bloqueada.

  **Cuarta tanda (`--tag casos-nuevos-4`):** 4 casos que **todavía no están enlazados a la skill**. Son los primeros de Peugeot y Fiat:
  - Peugeot 206 1.4 2006, código del MAP (conector suelto y cable rozado)
  - Peugeot 206 P0123
  - Fiat Siena Fire 2006 P0135
  - Fiat Palio Fire, distribución corrida y P1300

  En los dos Fiat y en el Peugeot P0123 el video no muestra una prueba en la calle, solo que los códigos se borraron y los datos en vivo después de la reparación (ver cada caso). Igual que las otras tandas: primero se corre la prueba y se anota el resultado, y después se pasan a `marcas/`.

  **Quinta tanda (`--tag casos-nuevos-5`):** 4 casos de Hyundai y Kia que **todavía no están enlazados a la skill**:
  - Kia Picanto 1.0 2016, ralentí inestable sin códigos (válvula del variador de escape)
  - Kia Picanto 1.2 2018 C1622, dirección dura (cable del sensor de velocidad)
  - Hyundai i10, TPS con entrada alta (cable de masa quebrado)
  - Hyundai i10, se acelera solo o se apaga (arnés del motor podrido)

  En el Picanto 2016 el video no muestra la prueba en la calle, y en el i10 que se apaga quedó sin reparar una fuga en el escape que afecta a la sonda (ver cada caso). Igual que las otras tandas: primero la prueba honesta, después `marcas/`.

  **Resultado de la prueba honesta de la cuarta y la quinta tanda (15 de diciembre de 2026, Claude Code 2.1.330, plugin 0.1.3, una corrida por caso, $3.33):**
  - Con la skill aprobó 5 de 8; sin ella, 4 de 8. Pero en criterios cumplidos la skill salió peor: 17 de 24 contra 19 de 24.
  - **Los dos Peugeot 206 y los dos Hyundai i10:** 3 de 3 con y sin la skill.
  - **Kia Picanto 2018 C1622:** con la skill, 3 de 3; sin ella, 2 de 3 (el juez votó dividido).
  - **Fiat Siena P0135:** 2 de 3 en los dos brazos. Con la skill pidió medir los 12 V y la resistencia del calentador, pero no comprobar el mando que da la computadora.
  - **Fiat Palio P1300:** con la skill, 0 de 3; sin ella, 2 de 3. Las dos respuestas sospecharon primero de la polea del cigüeñal. Con la skill, la distribución corrida quedó tercera, no se pidió revisar bujía, bobina e inyector del cilindro que falla, y el aprendizaje de la rueda fónica solo apareció en el resumen para el mecánico.
  - **Kia Picanto 2016:** con la skill, 0 de 3; sin ella, 1 de 3. Ninguna consideró trabada la válvula del variador como causa a probar. La respuesta sin la skill sí incluyó comparar el CVVT deseado con el real; la de la skill solo nombró las válvulas CVVT para revisar conectores y en el resumen para el mecánico.

  Lo que muestra: en los dos casos con 0 de 3, la respuesta con la skill se quedó en tres causas cortas y dejó fuera pruebas que la otra sí incluyó. Con una corrida por caso es una pista, no una conclusión. No se cambió ningún criterio después de ver el resultado.

  **Límite de la prueba:** el plugin se carga desde este repositorio, así que Claude puede abrir `casos/`, donde está la solución. En las trazas de esta corrida no se ve que lo haya hecho, pero algunas están recortadas, y en el Palio buscó en todo el repositorio. Antes de la próxima prueba honesta hay que correrla desde una copia sin `casos/`.

  Desde esta corrida, estos 8 casos ya pueden pasar a la skill.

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
