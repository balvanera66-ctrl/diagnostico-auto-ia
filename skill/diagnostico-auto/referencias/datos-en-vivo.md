# Datos en vivo, grabaciones y pruebas internas

## Cómo leer los datos en vivo (motor caliente, lazo cerrado)

| Dato | Normal | Interpretación |
|---|---|---|
| COOLANT_TEMP | 85–105 °C | Si se queda en menos de 75 °C, el termostato está abierto. Más de 110 °C es sobrecalentamiento. |
| Ajuste corto + largo (suma) | entre −10 % y +10 % | **Positivo alto (>+10 %)**: mezcla pobre; la computadora agrega combustible porque entra aire de más o llega poco combustible (aire falso por vacío, MAF sucio, poca presión de combustible, inyectores tapados). **Negativo alto (<−10 %)**: mezcla rica (inyector goteando, regulador de presión, sensor de temperatura falso, sonda O2 dañada). |
| Ajustes altos solo en ralentí, normales a 2500 rpm | — | Casi siempre es **aire falso** (fuga de vacío): la misma fuga pesa mucho cuando entra poco aire y casi nada cuando entra mucho. |
| Ajustes altos en ralentí que bajan, pero siguen en más de +10 % a 2500 rpm | — | Una fuga de vacío sola no suele explicarlo: sospecha también de **poco combustible** (bomba, filtro, regulador) o de un **MAF** que mide de menos, y mide presión y caudal. |
| Ajustes altos que empeoran con las rpm | — | Problema de **caudal de combustible** (bomba, filtro) o del **MAF**. |
| O2 B1S1 (antes del catalizador) | oscila 0.1–0.9 V varias veces por segundo | Si queda fija o lenta, la sonda está vieja. Fija baja: mezcla pobre. Fija alta: mezcla rica. Una sola lectura no alcanza: usa `grabar_datos`. |
| O2 B1S2 (después del catalizador) | estable, ~0.5–0.8 V | Si copia a B1S1, el catalizador está agotado (P0420/P0430). |
| MAF en ralentí | En g/s: aprox. 1 g/s por cada litro de cilindrada (2.0 L ≈ 2–4 g/s; un 1.2 L turbo marcó 2.3 g/s y estaba bien). En voltios depende del sensor: compáralo con el dato de ese motor | Bajo: MAF sucio o aire que entra después del MAF. **Si el ralentí es normal, un MAF bajo ya apunta al sensor**: limpiarlo cuesta poco y va antes que buscar fugas de vacío. En un Mazda3 2010 con P0171, 1.97–2.10 V en ralentí (contra 2.7–3.7 V de referencia) era el MAF sucio ([caso](../../../casos/mazda-3-2010-p0171.md)). |
| INTAKE_PRESSURE (MAP) en ralentí | 25–40 kPa | Alta en ralentí: fuga de vacío, motor débil o problema de distribución. |
| CONTROL_MODULE_VOLTAGE con motor en marcha | 13.5–14.7 V | Menos de 13 V: alternador. Más de 15 V: regulador. |
| ENGINE_LOAD en ralentí | 15–35 % | — |
| OIL_TEMP | 90–120 °C | Más de 130 °C: aceite degradado, nivel bajo o carga extrema. |
| FUEL_RAIL_PRESSURE_VAC / _DIRECT | inyección indirecta ≈ 250–400 kPa · directa ≈ 3–20 MPa (sube con la carga) | Baja o que cae al acelerar: bomba, filtro o regulador. Confirma con el valor de fábrica del motor. |
| BAROMETRIC_PRESSURE | ≈ 101 kPa a nivel del mar; baja con la altura (≈ 78 kPa a 2240 m) | En altura, el MAP en ralentí y el MAF también son más bajos: no los confundas con una falla. |
| Arranque en frío (auto parado toda la noche) | COOLANT_TEMP, INTAKE_TEMP y AMBIANT_AIR_TEMP casi iguales (±5 °C) | Si uno está muy distinto de los otros dos, ese sensor miente, y la computadora calcula mal la mezcla. |

**Bancos:** el banco 1 es el lado del cilindro 1. El banco 2 solo existe en motores con dos filas de cilindros (V6, V8, bóxer). Si el problema está en un solo banco, la causa es de ese lado (fuga de vacío, inyector o sonda). Si está en ambos, es algo que comparten (MAF, presión de combustible).

## Grabaciones (`grabar_datos`)

Una sola lectura no muestra si algo oscila, está lento o es inestable. Graba cuando:
- Hay códigos de sonda O2, catalizador (P0420/P0430) o mezcla (P0171/P0172/P0174/P0175).
- El síntoma es ralentí inestable, tironeo o "se siente raro" sin códigos.
- Una lectura puntual muestra un valor dudoso y quieres confirmar si es constante.

**Antes de interpretar, revisa `muestras_por_segundo`.** Un ELM327 lee de 5 a 20 valores por segundo **en total**, repartidos entre todos los sensores pedidos. Si una sonda O2 tiene menos de 5 muestras por segundo, el conteo de cruces sale más bajo que el real y una sonda sana parecería lenta. En ese caso, vuelve a grabar pidiendo solo esa sonda antes de opinar.

**Cómo grabar cada caso** (motor caliente y en lazo cerrado):

| Prueba | Pedido | Normal | Falla |
|---|---|---|---|
| Sonda O2 delantera (B1S1, B2S1) | `sensores=["O2_B1S1"]`, 10 s, el usuario mantiene ~2500 rpm | **8 o más** `cruces_por_10s`, mínimo < 0.2 V y máximo > 0.8 V | **Lenta**: recorre todo el rango pero cruza menos de 8 veces. **Trabada**: el rango (máximo − mínimo) es menor a 0.3 V; con promedio bajo indica mezcla pobre o sonda muerta, con promedio alto indica mezcla rica. |
| Catalizador | `sensores=["O2_B1S1", "O2_B1S2"]`, 10–15 s a ~2500 rpm | La trasera (S2) cruza mucho menos que la delantera y con poco rango | Si la trasera cruza casi tanto como la delantera, el catalizador ya no almacena oxígeno. |
| Ralentí | `sensores=["RPM", "SHORT_FUEL_TRIM_1"]`, 15–20 s en ralentí, sin aire acondicionado | Variación de RPM (máximo − mínimo) menor a 100 rpm | Más de 100 rpm: ralentí inestable (fallo de encendido, fuga de vacío o cuerpo de aceleración sucio). Si además el ajuste corto salta más de 20 puntos, sospecha fallo de encendido o fuga intermitente. |
| Mezcla | ajustes de combustible, 15 s en ralentí y luego 15 s a 2500 rpm | Suma de ajustes entre −10 % y +10 % | Compara los dos regímenes con la tabla de datos en vivo (vacío o caudal de combustible). |

**Autos sin catalizador:** si se lo quitaron, la sonda trasera oscila como la delantera. Es lo esperado y no indica una sonda dañada: no la cambies por eso. Pueden aparecer P0420 / P0430. Si la trasera copia a la delantera, pregunta si el auto conserva el catalizador antes de culpar a una pieza.

**Sondas de banda ancha:** muchos autos modernos (Toyota, Honda y otros desde ~2005) llevan adelante una sonda de banda ancha (A/F), que no oscila entre 0.1 y 0.9 V. Si `O2_B1S1` sale en `no_soportados` pero `O2_B1S2` sí aparece, probablemente sea de banda ancha: la regla de los cruces no aplica a esa sonda, solo a la trasera.

## Pruebas internas (`leer_pruebas_monitores`, modo 06)

La computadora prueba sus sistemas mientras el auto anda y guarda cada resultado con sus límites. El modo 06 muestra esos resultados aunque todavía no haya ningún código: sirve para ver una falla que está empezando. Cada marca reporta pruebas distintas. En autos anteriores a CAN (aprox. 2008) no hay fallos por cilindro y las pruebas salen con número y sin unidad: sirve ver si pasan o fallan, pero no adivines qué miden. Qué mide cada número lo define el fabricante para cada modelo y motor: la del Tracker 2002 2.5 L está en [chevrolet](../marcas/chevrolet.md). Las de `sin_resultado` no pasaron ni fallaron: lo habitual es que todavía no se hayan corrido, y para eso hay que manejar.

**Fallos por cilindro (`fallos_por_cilindro`):**
- **Compara los cilindros entre sí**, no con un número fijo. Los conteos dependen de la marca y de cómo se manejó el auto.
- **Un cilindro muy por encima de los demás** (por ejemplo 40 contra 0–2): ese cilindro está fallando aunque no haya P030x todavía. Sigue el atajo de P0300–P0308 en [códigos](codigos.md): intercambiar la bobina o la bujía y volver a leer.
- **Todos parecidos y altos:** causa común (mezcla, vacío, combustible), igual que un P0300.
- **`promedio_ultimos_10_ciclos`** es más estable. **`ciclo_actual`** se reinicia en cada viaje y sirve para comprobar una reparación recién hecha.
- **Todos en 0 con síntomas claros:** algunas marcas no actualizan este dato. No concluyas "no hay fallos": usa una grabación de ralentí.

**Otras pruebas (`pruebas`):** cada prueba muestra su valor, sus límites y si `pasa` o `FALLA`.
- Una prueba que **FALLA** señala el sistema que va a encender la luz pronto. Un catalizador cerca de su límite, por ejemplo, anticipa un P0420.
- Las pruebas con nombre "Prueba del fabricante 0x…" no tienen descripción estándar, y su escala puede no ser exacta. Confía en el resultado (pasa / FALLA) más que en el valor.
- Los resultados se actualizan solo cuando el monitor vuelve a correr. Después de borrar códigos o de una reparación, hay que manejar antes de leer.
