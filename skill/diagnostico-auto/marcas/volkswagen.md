# Volkswagen

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Jetta A4 / Clásico (2.0 L 8 válvulas) y Jetta A6 / Bora (2.5 L 5 cilindros)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Temperatura que salta, ventilador que no prende o no se apaga, arranque difícil en frío, consumo alto | **Sensor de temperatura del refrigerante** (ECT) defectuoso | Prueba de arranque en frío: tras una noche parado, `COOLANT_TEMP` debe coincidir con `INTAKE_TEMP` y la temperatura ambiente (±5 °C). Revisar también que el dato no salte en caliente | Sin verificar |
| P0171 | Sistema de ventilación del cárter (válvula PCV o mangueras de respiración) roto, que deja entrar aire falso | Ajustes altos en ralentí que vuelven a lo normal a 2500 rpm; revisar las mangueras del cárter y la válvula PCV. En el 2.5 L, la válvula PCV es una causa frecuente | Sin verificar |
| P0300 o P030x | Bobinas de encendido (bloque en el 2.0 L, una por cilindro en el 2.5 L) | Intercambiar la bobina (2.5 L) y ver si el fallo se muda de cilindro; revisar fallos por cilindro en el modo 06 | Sin verificar |
| P0441 / P0455 (EVAP) | Tapa del tanque o válvula de purga del canister | Revisar la tapa primero; después, que la válvula de purga cierre bien | Sin verificar |

## Jetta 2.0 L (2006–2010)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171 | Válvula PCV dañada que deja entrar aire sin medir | La revisión visual puede no mostrar nada. Prueba de humo en la admisión: sale humo por la válvula PCV | Confirmado: [caso](../../../casos/volkswagen-jetta-2006-2010-p0171.md) |

## Jetta 2.0 L (2012)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0300 con P0301, tironeo, check engine que parpadea, olor a gasolina | Cable de bujía dañado que da chispa débil | El contador de fallos por cilindro muestra que falla uno solo. Lámpara de chispa primero en la torre de la bobina y después en la punta del cable: si en la bobina la chispa es fuerte y en la punta del cable es débil, es el cable. Medir su resistencia no lo delata: falla con carga | Confirmado: [caso](../../../casos/volkswagen-jetta-2012-p0300-p0301.md) |

## Vento (México, 2014–2022, 1.6 L)

**Ojo con el nombre:** en Argentina y otros países "Vento" es el **Jetta** (por ejemplo, el 2.5 L). Si el motor no es 1.6, usa las secciones del Jetta. No se vendió en EE. UU.: no hay datos de la NHTSA ni se encontró un llamado de Profeco sobre fallas de motor (sí de la bolsa de aire del 2014).

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0300 a P0304, tiembla en ralentí, pierde fuerza | Bobina o bujías **[F32]** | Si lleva una bobina por cilindro, intercambiarla con otra: si el código se muda, es la bobina | Sin verificar |
| Automático de 6: golpe de 1.ª a 2.ª, tarda en entrar D o R, se queda en una velocidad | Aceite de la caja degradado por calor y falta de cambio; después, cuerpo de válvulas **[F32]** | Leer los códigos de la caja y revisar nivel y estado del aceite antes de abrirla (🏪). Si patina en marcha: 🔴 | Sin verificar |
| Olor dulce, baja el anticongelante, sube la temperatura | Fuga en la bomba de agua o en la carcasa del termostato **[F32]** | En frío, buscar residuo seco alrededor de las dos piezas; prueba de presión del sistema (🏪) | Sin verificar |
| Golpeteo metálico en frío que baja al calentar, consume aceite | Desgaste interno o aceite de viscosidad incorrecta **[F32]** | Medir el consumo entre cambios. Si el ruido sigue en caliente, presión de aceite y compresión (🏪) | Sin verificar |
| No arranca y el tablero dice **SAFE** | El inmovilizador no reconoce la llave | Probar con la segunda llave y revisar el voltaje de la batería. No cambiar la computadora ni el tablero: van emparejados con la llave | Sin verificar |

## Gol (2008 en adelante, 1.0 y 1.6 L)

No se vende en EE. UU.: no hay datos de la NHTSA.

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Ruido interno del motor (1.0 VHT, de abril de 2008 en adelante, Brasil) | Lubricación deficiente. Volkswagen de Brasil cambió el aceite sin costo en 2009 y pidió cambiarlo cada 6 meses o 10 000 km **[F31]** | Revisar nivel, tipo y fecha del último cambio de aceite, y medir la presión (🏪). Con la luz de aceite encendida: 🔴 apagar el motor | Campaña del fabricante **[F31]** |
| P0300 a P0304, tironeo con carga o con humedad (1.6) | Bobina, cables o bujías | Lámpara de chispa en la bobina y luego en la punta de cada cable: si es fuerte en la bobina y débil en la punta, es el cable | Sin verificar |

**Bolsas de aire Takata (México) [F28]:** hay alertas para Gol 2009 (48/2021), 2010 (102/2023), 2011 y 2012 (62/2024), 2014 (57/2025), 2015 (93/2025) y 2016 (70/2023). El generador de gas puede lanzar fragmentos al activarse. Pregunta en la agencia con el VIN aunque la luz de airbag esté apagada y aunque la campaña haya vencido.

## Datos oficiales (NHTSA)

Datos de la NHTSA (mercado de EE. UU.), consultados el 1 de diciembre de 2026. Los llamados se citan como **[F4: campaña]** y las quejas como **[F5]** (ver [fuentes](../referencias/fuentes.md)). Un llamado aplica solo a ciertos números de serie: el dueño lo confirma con su VIN en la agencia.

### Jetta (2011–2018)

**Quejas [F5]:** 2623. El sistema **eléctrico** es el más reportado (27 %); después, motor (20 %), tren motriz (15 %) y combustible (11 %).

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 20V648000 | 2016–2018 | Los tornillos del riel de inyectores se pueden aflojar con el tiempo | Olor a gasolina en el cofre; riesgo de incendio. No manejar (🔴) |
| 15V028000 | 2014–2015 | Falla de un sello del sistema de inyección | Fuga y olor a gasolina; riesgo de incendio. No manejar (🔴) |
| 17V070000 | 2017 (motor 1.4) | Defecto de fundición del bloque que puede trabar el motor | Ruido de motor; el motor se puede trabar y bloquear las ruedas |
| 15V705000 | 2015–2016 | Se puede romper la leva que mueve la bomba de vacío del freno | El pedal de freno se pone duro y el auto tarda más en frenar |
| 14V182000 | 2014 (1.8 turbo automático) | Fugan los sellos entre el enfriador de aceite y la transmisión | Fuga de líquido de transmisión; riesgo de incendio |

## Boletines del fabricante (NHTSA)

Boletines técnicos, campañas de servicio y extensiones de garantía que el fabricante envió a la NHTSA **[F20]** (ver [fuentes](../referencias/fuentes.md)). Las **extensiones de garantía son programas de EE. UU.**: en otros países pregunta en la agencia con el VIN si aplican. La información técnica (qué falla, con qué código y cómo se repara) sirve en cualquier país.

### Jetta

| Boletín | Años | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10126874 | 2011–2012 (2.5 L) | Garantía de emisiones del sensor de presión del aire secundario extendida a 10 años / 120 000 millas, bajo condiciones específicas | Códigos del sistema de aire secundario |
| 10149887 | 2012–2014 | Extensión de garantía de la cadena de distribución y su tensor | Ruido de cadena al arrancar o códigos de correlación de distribución (P0016) |
| 10169141 | 2011–2014 | Extensión de garantía de la bomba de agua | Pérdida de refrigerante o sobrecalentamiento |
| 10198167 | 2013, 2014, 2016 y 2017 (motores CBFA y CCTA, 2.0 turbo) | Extensión de garantía del múltiple de admisión | Fallas de admisión en esos motores |
| 10037349 | 2011 | Extensión de garantía por problemas de arranque difícil en autos que ya tuvieron una campaña anterior | Arranque difícil |

## Llamados de Profeco (México)

Alertas oficiales **[F28]**, consultadas el 30 de diciembre de 2026 (ver [fuentes](../referencias/fuentes.md)). La reparación es sin costo **solo si el VIN está incluido**: dilo como posibilidad y pide confirmarlo en la agencia.

| Alerta | Modelo y años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 23/2024 | Jetta Trendline 2019 y 2020 (15 385 autos) | Interruptor de encendido y arranque que falla con el calor | El motor se apaga andando |
| 25/2019 y 60/2019 | Jetta 2019 (260 autos) | Soldadura de una válvula del tanque de combustible | 🔴 Olor o fuga de gasolina |
| 24/2021 | Jetta y Golf 2020, Tiguan 2020 y 2021 | Manguera del freno delantero que roza con la dirección | 🔴 Fuga de líquido de frenos o menor frenado |
| 79/2023 | Vento 2014, Passat 2008–2010, Polo 2013 y otros | Bolsa de aire Takata del conductor | Nada: puede no encender ninguna luz |

Algunas campañas de Volkswagen se publicaron con vigencia de 12 meses. Pregunta de todos modos: la agencia dice con el VIN si la reparación sigue pendiente.
