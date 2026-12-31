# Dodge, Chrysler y RAM

Las tres marcas son del mismo grupo (hoy Stellantis) y comparten motores, transmisiones y módulos. Muchas fallas de un modelo se repiten en otro: por ejemplo, la 545RFE va en la Ram y en algunos Jeep ([jeep.md](jeep.md)).

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Dakota (2004, 3.7 L V6)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0335, tarda en arrancar o no arranca | Falso contacto en el conector del sensor del cigüeñal | Con osciloscopio o con el tacómetro al dar marcha: si la señal aparece al mover el arnés junto al conector, es el conector y no el sensor | Confirmado: [caso](../../../casos/dodge-dakota-2004-p0335.md) |

**Notas del modelo:** el caso pasó dos semanas después de un trabajo en las cabezas del motor. Después de una reparación grande, revisa primero los conectores que se movieron.

**Quejas de dueños [F5]:** 206 en el año 2004, sobre todo de dirección (74) y suspensión (45). Ninguno de sus llamados a revisión sirve para diagnosticar fallas de motor o transmisión.

## Ram 1500 (2006–2007)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0750 (solenoide de baja y reversa), transmisión 545RFE | Bloque de solenoides dañado, aunque su resistencia mida normal (1.5–1.6 Ω, igual que los demás) | Antes de culpar a la computadora, intercambiar en el conector los cables de dos solenoides: si el código cambia (por ejemplo a P0765), la falla sigue al bloque de solenoides | Confirmado: [caso](../../../casos/dodge-ram-1500-2006-p0750.md) |
| P0507, ralentí alto con el acelerador cerrado (0 %), motor 4.7 L V8 | Codo de 90° de la manguera de la PCV roto atrás del múltiple de admisión | Prueba de humo en la admisión: sale humo por la parte trasera del motor. No es la válvula de ralentí (IAC) si ya se cambió y la falla siguió | Confirmado: [caso](../../../casos/dodge-ram-2007-p0507.md) (la fuga se ubicó con humo; el video no muestra la reparación) |

**Notas del modelo:** el 4.7 de 2007 todavía usa acelerador por cable con válvula IAC, así que un ralentí alto con el acelerador en 0 % casi siempre es aire que entra por otro lado.

**Llamados a revisión [F4]:**

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 05V461000 | 2006, 4x4 | El módulo de potencia (TIPM) tiene mal calibrada la caja de transferencia | La caja de transferencia se pasa sola a neutral; estacionado sin freno de mano, el auto puede rodar |
| 14V795000 | 2006–2007, transmisión manual (fabricadas de julio de 2005 a julio de 2006) | Se rompe el resorte del interruptor del clutch que deja arrancar | No arranca, o se mueve al dar marcha |
| 15V313000 | 2004–2008 | La bolsa de aire del conductor puede absorber humedad y su inflador reventar | Nada antes de un choque. Es un riesgo grave: confirmar con el VIN en la agencia |

**Quejas de dueños [F5]:** 1351 entre 2006 y 2007, sobre todo de bolsas de aire (365), sistema eléctrico (194) y luces (181).

## Chrysler 300 (2005–2010) y modelos hermanos (Dodge Charger, Magnum, Challenger)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| U0121 (sin comunicación con el ABS), luces de ABS, freno y control de tracción | Fusible del módulo del ABS fundido | Si el escáner no se conecta con el ABS, revisar con el diagrama los dos fusibles del módulo antes que el módulo | Confirmado: [caso](../../../casos/chrysler-300-u0121.md) (año del auto no indicado) |

**Llamados a revisión [F4]:**

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 05V460000 | 2005–2006, transmisión 42RLE | El tapón que sujeta el eje del trinquete de estacionamiento puede estar mal puesto | La palanca no queda en "P"; sin freno de mano, el auto puede rodar |
| 06V341000 | 2007, automático | Software de la computadora del motor | Las ruedas se traban un momento si se pasa de D a N y de vuelta a D a más de 64 km/h (40 mph) |
| 14V567000 | 2008 (fabricados de mayo de 2007 a mayo de 2008) | La llave (FOBIK) se queda trabada entre "START" y "ON" | Fallan funciones eléctricas, o el motor se apaga andando si la llave se va a "OFF" |
| 10V200000 | 2010 | El módulo de encendido inalámbrico (WIN) tiene el seguro trabado | La llave sale sin que la palanca esté en "P" |
| 15V313000 | 2005–2010 | La bolsa de aire del conductor puede absorber humedad y su inflador reventar | Nada antes de un choque. Es un riesgo grave: confirmar con el VIN en la agencia |

**Quejas de dueños [F5]:** 4490 entre 2005 y 2010, sobre todo de bolsas de aire (1015), sistema eléctrico (940), tren motriz (888) y motor (700).

**Datos de la NHTSA:** son del mercado de EE. UU. Un llamado aplica solo a ciertos números de serie; el dueño lo confirma con su VIN en la agencia.

## Llamados de Profeco (México)

Alertas oficiales **[F28]**, consultadas el 30 de diciembre de 2026 (ver [fuentes](../referencias/fuentes.md)). La reparación es sin costo **solo si el VIN está incluido**: dilo como posibilidad y pide confirmarlo en la agencia.

| Alerta | Modelo y años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 49/2018 | Ram 1500 y 2500 2014–2018, Ram 4000, Journey, Durango, Charger, Challenger y Chrysler 300, aprox. 2014–2018; también Jeep Wrangler, Cherokee y Grand Cherokee (122 208 vehículos) | Programa del control de crucero | 🔴 No puede cancelar el control de crucero. Mientras se corrige: no usarlo |
| 34/2018 | Ram 2500 y 4000 2010–2017 (49 713 camionetas) | Seguro que bloquea la palanca de la automática | 🔴 La palanca sale de P sin pisar el freno o sin llave: usar siempre el freno de mano |
