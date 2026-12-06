# Síntomas sin código

Para cuando no hay escáner, no hay códigos o el problema está en un sistema que el OBD2 no vigila (frenos, suspensión, dirección, la mayoría de los ruidos).

En cada síntoma: **lo urgente primero** (🔴), qué revisar, qué puede aportar el escáner si lo hay, y el veredicto más probable (💻 / 🔧 / 🏪). Pregunta lo que falte (desde cuándo, en frío o en caliente, a qué velocidad) solo si cambia el diagnóstico.

## Luces del tablero

El color dice la gravedad:
- **Rojo:** problema grave o de seguridad. Dejar de manejar y llevarlo en grúa. Por ejemplo, la temperatura, la presión de aceite, la batería o los frenos.
- **Amarillo o naranja:** hay que revisar o reparar pronto. Por ejemplo, el check engine fijo, el ABS o la presión de llantas.
- **Verde o azul:** un sistema está funcionando (luces altas, crucero). No es una falla.

El check engine **parpadeando** es la excepción: es amarillo, pero se trata como 🔴 (fallo de encendido fuerte que destruye el catalizador).

## No arranca

**Primero distingue qué pasa al girar la llave:**

| Qué pasa | Causas más probables | Qué revisar | Veredicto |
|---|---|---|---|
| No hace nada, hace un clic, o el motor gira muy lento | Batería descargada o gastada · bornes sulfatados o flojos · motor de arranque | Prende la luz interior y da marcha: si se apaga o baja mucho, la batería no tiene fuerza. Revisa y limpia los bornes. Una batería puede marcar 12.6 V y aun así no tener fuerza: la prueba de carga lo dice. Ver [batería](pruebas.md#batería-y-alternador) | 🔧 |
| Ruido de giro sin que el motor se mueva, o rechinido | Motor de arranque o su engrane | — | 🏪 |
| El motor gira normal pero no enciende | Sin combustible (nivel, bomba) · sin chispa · inmovilizador (la llave no es reconocida) · sensor del cigüeñal · motor ahogado | Revisa el nivel de gasolina primero. Fíjate si la luz de la llave o del candado parpadea (inmovilizador). Con la llave en ON, escucha si la bomba de combustible zumba unos segundos. No des marcha por mucho tiempo: descarga la batería | 🔧 → 🏪 |

**Con escáner:** si al dar marcha el dato de RPM marca 0, el sensor del cigüeñal no da señal (P0335). Revisa también si hay un llamado a revisión por la bomba de combustible en [marcas/](../marcas/).

## Se calienta

🔴 **Si la aguja llega al rojo o se enciende la luz de temperatura:** orillarse con las intermitentes, apagar el motor, bajarse y alejarse del camino, y pedir grúa. Agregar refrigerante y seguir manejando es peligroso: puede causar quemaduras graves y daños caros al motor. **Nunca abrir el tapón del radiador o del depósito con el motor caliente**: el sistema está a presión.

Otras señales de sobrecalentamiento: olor dulce (refrigerante que se quema), vapor bajo el cofre, refrigerante en el piso, y golpeteos o tics en el motor.

| Causas más probables | Qué revisar (con el motor frío) | Veredicto |
|---|---|---|
| Refrigerante bajo por una fuga (manguera, radiador, bomba de agua) · termostato trabado cerrado · ventilador que no prende · radiador tapado · junta de cabeza | Nivel en el depósito, manchas debajo del auto (ver fugas) y si el ventilador prende cuando el motor está caliente | 🏪 |

**Con escáner:** `COOLANT_TEMP` muestra la temperatura real. Si pasa de 100–105 °C y el ventilador no prende, revisa el ventilador. Si sube y baja mucho, puede faltar refrigerante o haber aire en el sistema.

## Humo

| Qué se ve | Qué significa | Veredicto |
|---|---|---|
| 🔴 **Humo o vapor saliendo del cofre** (no del escape) | Algo se fuga sobre una parte caliente, o el motor se sobrecalentó. Orillarse y revisar con cuidado. Si sale humo andando, pedir grúa | 🏪 |
| Vapor blanco fino al arrancar en frío que desaparece en minutos | Condensación del escape. **Normal** | 💻 (nada que reparar) |
| Humo blanco espeso, con olor dulce, que no se va | El motor quema anticongelante: típicamente la junta de cabeza; a veces la cabeza o el bloque agrietados. Puede verse espuma blanca debajo del tapón del aceite | 🏪 |
| Humo azul o gris azulado | El motor quema aceite: sellos de válvula o anillos gastados. Revisar seguido el nivel de aceite | 🏪 |
| Humo negro | Mezcla demasiado rica: filtro de aire tapado, sensores (O2, MAF) o inyectores | 🔧 → 🏪 |

**Con escáner:** con humo negro, mira los ajustes de combustible (muy negativos = mezcla rica) y busca códigos P0172/P0175.

## Olores

| Olor | Causa probable | Qué hacer | Veredicto |
|---|---|---|---|
| 🔴 **Gasolina** (lejos de la gasolinera) | Fuga en mangueras, inyectores o regulador; a veces solo la tapa del tanque floja; o el EVAP | Revisar la tapa primero. Si no es eso, **no arrancar** hasta encontrar la fuga: riesgo de incendio. Lo mejor es la grúa | 🏪 |
| 🔴 **Plástico o cable quemado** | Corto circuito, un componente eléctrico derretido, o una bolsa pegada al escape | Orillarse de inmediato | 🏪 |
| 🔴 **Alfombra quemada** | Catalizador sobrecalentado (puede verse al rojo debajo del auto) | Orillarse de inmediato y pedir grúa. Casi siempre hay fallos de encendido detrás | 🏪 |
| Dulce (como miel) | Fuga de anticongelante: adentro del auto, el radiador de la calefacción (se empañan los vidrios); afuera, mangueras, radiador o bomba | Revisar el nivel; un auto con fuga de refrigerante se puede sobrecalentar | 🔧 / 🏪 |
| Huevo podrido | Catalizador que no trabaja bien o demasiado combustible | Diagnosticar también por qué falló el catalizador, o el nuevo durará poco | 🏪 |
| Aceite quemado | Fuga de aceite sobre el escape o el motor; si fue justo después de un cambio de aceite, tapón, filtro o tapa flojos | Revisar el nivel de aceite; si sale humo del cofre andando, grúa | 🔧 / 🏪 |
| Goma quemada | Banda que patina (con chirrido) o que roza una manguera | Detenerse y revisar las bandas: si se rompe, el motor se puede sobrecalentar | 🏪 |
| Humedad (al usar el A/C o la calefacción) | Moho en la caja del evaporador; drenaje tapado | Cambiar el filtro de cabina y destapar el drenaje | 🔧 |

## Fugas: el color del líquido

| Color | Qué líquido es | Veredicto |
|---|---|---|
| Naranja brillante, amarillo o verde | Anticongelante: mangueras, radiador, bomba de agua, juntas. No ignorarla: puede sobrecalentar el motor | 🏪 |
| Negro o café | Aceite de motor: sellos y juntas | 🔧 / 🏪 |
| Rojo o café rojizo | Transmisión automática o dirección hidráulica | 🏪 |
| Ámbar espeso y limpio | Transmisión manual o diferencial | 🏪 |
| Transparente, como agua, debajo del lado del pasajero | Agua del aire acondicionado. **Normal** | 💻 (nada que reparar) |

Una fuga grande: no manejar hasta revisarla.

## Ruidos

| Ruido | Causa probable | Veredicto |
|---|---|---|
| 🔴 Rechinido metálico al frenar | Pastillas gastadas hasta el metal: dañan los discos y frenan menos | 🏪 |
| 🔴 Golpeteo fuerte del motor con la luz de aceite | Falta de aceite o de presión de aceite. Apagar el motor | 🏪 |
| Chillido al frenar | El testigo de desgaste de las pastillas avisa que ya toca cambiarlas | 🏪 |
| Chirrido al arrancar o al acelerar | Banda floja o gastada | 🔧 / 🏪 |
| Clic al girar el volante a fondo | Junta homocinética gastada | 🏪 |
| Zumbido que aumenta con la velocidad | Rodamiento de rueda | 🏪 |
| Traqueteo debajo del auto | Escape o protector suelto | 🔧 / 🏪 |
| Tic o golpeteo con el motor caliente | Puede ser sobrecalentamiento o falta de lubricación | 🏪 |

## Vibración

| Cuándo vibra | Causa probable | Qué puede aportar el escáner | Veredicto |
|---|---|---|---|
| En ralentí, parado | Fallo de encendido · soportes del motor rotos | Fallos por cilindro (modo 06) y grabación de RPM | 🔧 → 🏪 |
| A cierta velocidad (por ejemplo, entre 80 y 100 km/h) | Llantas desbalanceadas o dañadas | Nada: no es del motor | 🏪 |
| Al frenar (el volante o el pedal tiemblan) | Discos de freno deformados | Nada | 🏪 |
| Al acelerar | Juntas homocinéticas · soportes del motor | Nada | 🏪 |

## Consumo alto de gasolina

| Causa probable | Qué revisar | Veredicto |
|---|---|---|
| Llantas con poca presión · filtro de aire tapado · frenos que arrastran | Presión de llantas en frío; filtro de aire; si una rueda está más caliente que las otras después de manejar | 🔧 |
| Motor que no llega a temperatura (termostato abierto) | `COOLANT_TEMP` debe pasar de 80 °C en pocos minutos de manejo | 🔧 / 🏪 |
| Sensor de temperatura que miente · sonda O2 · mezcla rica | Ajustes de combustible muy negativos, prueba de [sensores en frío](pruebas.md#sensores-de-temperatura-en-frío) | 🔧 / 🏪 |

## Pierde fuerza o tironea

| Causa probable | Qué revisar | Veredicto |
|---|---|---|
| Modo de emergencia (potencia reducida) | Luz del check engine o de potencia reducida; códigos del acelerador (P2135, P0122/P0123) | 🏪 |
| Fallos de encendido | Códigos P0300–P0308 o fallos por cilindro (modo 06) | 🔧 → 🏪 |
| Poco combustible (bomba, filtro) | Ajustes de combustible altos en todo el rango; [presión de combustible](pruebas.md#presión-de-combustible) | 🏪 |
| Catalizador tapado | Pierde fuerza sobre todo en subida o a alta velocidad; vacío del motor que baja al acelerar | 🏪 |
| Transmisión que patina | Las RPM suben sin que el auto acelere. Ver la CVT o la transmisión de doble embrague en [marcas/](../marcas/) | 🏪 |
