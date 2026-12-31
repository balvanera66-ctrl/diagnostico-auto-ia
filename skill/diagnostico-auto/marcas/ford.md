# Ford

Datos de la NHTSA (mercado de EE. UU.), consultados el 1 de diciembre de 2026. Los llamados se citan como **[F4: campaña]** y las quejas como **[F5]** (ver [fuentes](../referencias/fuentes.md)). Un llamado aplica solo a ciertos números de serie: el dueño lo confirma con su VIN en la agencia.

## Fiesta (2011–2019)

**Quejas de dueños [F5]:** 3177. El **tren motriz** aparece en el **47 %** de las quejas, seguido del motor (16 %). La transmisión es, por lejos, el sistema más reportado del modelo.

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Automático que tiembla, patina o duda al arrancar | Transmisión automática de doble embrague (PowerShift): embragues o módulo de control | Diagnóstico con escáner que lea el módulo de transmisión, en agencia o taller de transmisiones (🏪) | Fuente oficial **[F20: 10164604, 10199780]** (ver boletines abajo) |

**Llamados a revisión [F4]:**

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 17V209000 | 2014–2015 (Fiesta ST 1.6 turbo) | Si se maneja con poco refrigerante, la culata se puede sobrecalentar, agrietar y fugar aceite | Temperatura alta, pérdida de refrigerante, olor a aceite quemado; riesgo de incendio |

## Figo (2016, 4 cilindros)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P115E (flujo de aire de la mariposa en su límite de compensación) | Carbón alrededor de la mariposa | Con el motor apagado y frío, quitar el ducto y mirar el borde de la mariposa. Si hay carbón, limpiarla sin forzarla con los dedos, borrar el código, manejar unos días y volver a leer. Si está limpia, seguir diagnosticando antes de comprar piezas | Sin verificar |
| B1248 (direccional trasera derecha), B14B3 (posición derecha) y B148F (reversa) juntos | Conector, tierra o arnés de la calavera derecha | Probar todas las luces y seguir la [causa común](../referencias/codigos.md#varios-códigos-a-la-vez) | Sin verificar |

**Notas del modelo:**

- En un Figo 2016, `leer_codigos_falla` dio 0 códigos y `escanear_modulos` mostró P115E en el motor: corre las dos lecturas.
- Los códigos B no los leyó el ELM327, sino un escáner multimarca. Sus significados vienen de otros modelos de Ford o de listados no oficiales: confírmalos probando las luces.

## Focus (2012–2018)

**Quejas de dueños [F5]:** 12 562, el número más alto de los modelos revisados. El **tren motriz** aparece en el **49 %**; después, motor (17 %), dirección (13 %) y combustible (11 %).

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Automático que tiembla, patina o duda al arrancar | Transmisión de doble embrague (PowerShift) | Diagnóstico con escáner del módulo de transmisión (🏪) | Fuente oficial **[F20: 10164604, 10199780]** (ver boletines abajo) |
| Se apaga andando y no vuelve a arrancar (motor 2.0) | Válvula de purga del canister (EVAP) defectuosa | Ver llamado 18V735000 | Fuente oficial **[F4: 18V735000]** |
| P0087, arranque largo, rpm que se disparan al encender, sin fuerza (2.0 inyección directa) | Bomba de combustible de alta presión, montada sobre el motor | Presión del riel real muy por debajo de la deseada en datos en vivo | Confirmado: [caso](../../../casos/ford-focus-2014-p0087.md) |

**Llamados a revisión [F4]:**

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 18V735000 | 2012–2018 (2.0 GDI / GTDI) | La válvula de purga del canister puede fallar y crear demasiado vacío en el sistema de vapores de combustible | El motor se apaga andando, sin aviso, y puede no volver a arrancar |
| 26V369000 | 2012–2018 | Autos que recibieron mal la reparación del 18V735000 | Lo mismo: el motor se apaga de repente |
| 23V905000 | 2016–2018 | Puede fallar la banda de la bomba de aceite o su tensor | Pérdida de presión de aceite (luz de aceite), el motor se apaga y se pierde la asistencia de freno |
| 18V845000 | 2016–2018 (1.0 turbo, manual de 6) | El embrague se puede fracturar y dañar la transmisión | Falla del embrague, fuga de líquido de transmisión; riesgo de incendio |

## Expedition y F-150 con motor 5.4 L V8

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171 y P0174 juntos | Junta del múltiple de admisión con fuga (los sellos de goma cierran mejor en caliente) | Ajustes de +20 % o más en ralentí que bajan a 0 % a 3000 rpm y mejoran al calentar el motor. Rociar agua en las juntas de la admisión: donde el motor falla, está la fuga. Confirmar con prueba de humo | Confirmado: [caso](../../../casos/ford-expedition-2004-p0171-p0174.md) |

## Fusion 2.5 L (2013–2020)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0715 y P0717, golpe fuerte al meter D o R, no cambia de marcha | Conector dañado en el arnés del sensor de velocidad de entrada (debajo de la caja del filtro de aire) | Revisar el arnés y sus conectores antes de aceptar una reconstrucción de la transmisión | Confirmado: [caso](../../../casos/ford-fusion-2015-p0715-p0717.md) |

## Transit

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| U0100 y no da marcha, sobre todo después de trabajos de carrocería | Conector de la PCM mal encajado · humedad en la caja de fusibles | Con la llave en ON, la luz check engine debe encenderse al instante; si no, la PCM no comunica. Revisar que su conector esté bien encajado | Confirmado: [caso](../../../casos/ford-transit-u0100.md) |

## Taurus (2006, 3.0 L V6)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0420 con el motor andando bien | Catalizador agotado | Con el motor caliente, a unas 2000 rpm por varios minutos: si la sonda trasera copia a la delantera (misma frecuencia y amplitud), el catalizador ya no guarda oxígeno. Antes de cambiarlo, confirmar que no haya fallos de encendido que lo vuelvan a dañar. Si también sale P1000, faltan monitores por correr y pueden aparecer otros códigos | Confirmado: [caso](../../../casos/ford-taurus-2006-p0420.md) |

## Boletines del fabricante (NHTSA)

Boletines técnicos, campañas de servicio y extensiones de garantía que el fabricante envió a la NHTSA **[F20]** (ver [fuentes](../referencias/fuentes.md)). Las **extensiones de garantía son programas de EE. UU.**: en otros países pregunta en la agencia con el VIN si aplican. La información técnica (qué falla, con qué código y cómo se repara) sirve en cualquier país.

### Fiesta y Focus con transmisión DPS6 (PowerShift)

| Boletín | Años | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10164604 | 2011–2014 | Extensión de garantía por temblor del embrague y del sello del eje de entrada de la transmisión | Temblor al arrancar o al avanzar despacio |
| 10164603 | Fiesta 2014–2015, Focus 2014–2016 | Extensión de garantía por temblor del embrague | Temblor al arrancar o al avanzar despacio |
| 10199780 | Fiesta 2011–2015, Focus 2012–2016 | Garantía del módulo de la transmisión (TCM) extendida a 10 años / 150 000 millas | Pérdida intermitente de tracción andando, no arranca o falta de potencia |

## Llamados de Profeco (México)

Alertas y comunicados oficiales **[F28]**, consultados el 30 de diciembre de 2026 (ver [fuentes](../referencias/fuentes.md)). La reparación es sin costo **solo si el VIN está incluido**: dilo como posibilidad y pide confirmarlo en la agencia.

| Alerta | Modelo y años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| Comunicado del 7 de diciembre de 2026 | Expedition (y Lincoln Navigator) 2022–2024 (3162 vehículos) | Fuga en la línea del freno delantero | 🔴 Frena menos; puede haber líquido junto a una rueda delantera |
| 113/2024 | F-150 / Lobo 2014 | Sensor de velocidad de salida de la transmisión | 🔴 La caja baja sola a primera en marcha |
| 95/2024 | Escape 2020–2023 | El motor puede fallar y soltar aceite o vapor de gasolina | 🔴 Pierde fuerza, ruido metálico, humo u olor en el cofre: riesgo de incendio |
| 113/2025 | Explorer 2021, Edge 2021 y 2022, Bronco 2022 | Válvulas de admisión que se pueden romper | 🔴 Pierde fuerza de golpe, con daño grave al motor |
| 139/2025 y comunicado del 18 de marzo de 2026 | Bronco Sport 2021–2024 | Inyector de alta presión que se puede agrietar | 🔴 Olor a gasolina en el cofre: riesgo de incendio |
| Comunicado del 3 de marzo de 2026 | Explorer 2020–2022 (285 vehículos) | Tornillo del eje trasero que se puede romper | 🔴 Ruido fuerte y vibración al acelerar, pierde tracción y puede rodar aunque esté en P: poner el freno de mano |

No se encontraron alertas de motor, frenos o transmisión para Fiesta, Figo, Focus ni Fusion. El índice solo lista alertas de Ford desde 2023: no concluyas que esos autos no tienen llamados.
