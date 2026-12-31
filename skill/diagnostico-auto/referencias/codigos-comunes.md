# Guía de los códigos más comunes

Busca el código con Ctrl+F (o lee la sección del sistema). Las citas **[F…]** están en [fuentes.md](fuentes.md). La definición de cada código es la estándar **[F6]**; las causas sin cita son conocimiento general de taller.

**Veredicto más probable:** 💻 se resuelve con el escáner · 🔧 lo resuelves tú · 🏪 va al mecánico (ver [escaner-o-mecanico](escaner-o-mecanico.md)). Es una orientación: lo decide la prueba, no el código.

**Lo que más se repara, en orden** **[F7]**: catalizador, sonda O2, bobinas y bujías, MAF, tapa del tanque, válvula de purga del EVAP, bobinas, inyectores, termostato y reprogramación de la computadora. Antes de culpar a una pieza cara, descarta las de esta lista que sean más baratas.

**Circuito "bajo" o "alto"** (*Low / High*): casi siempre significa un cable cortado o en corto, un conector suelto o el sensor muerto, no una falla del sistema que mide. Revisa primero el conector y el cableado: ver [sensores con multímetro](pruebas.md#sensores-con-multímetro).

## Mezcla y combustible

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0171 / P0174 | Mezcla demasiado pobre (banco 1 / banco 2) | Fuga de vacío o de la PCV · MAF sucio · presión de combustible baja · inyectores tapados | Ajustes altos en ralentí que vuelven a lo normal a 2500 rpm = fuga de vacío ([caso](../../../casos/mitsubishi-eclipse-cross-2018-p0171.md)); los dos bancos pobres por igual = algo común a los dos, como el múltiple ([caso](../../../casos/mitsubishi-montero-38-p0171-p0174.md)); altos en todo el rango, aunque bajen un poco = combustible o MAF. Si el escáner muestra el MAF calculado, compáralo con el medido: si el medido es mucho menor, entra aire sin medir. Tapa una por una las entradas sospechosas (PCV, cánister) hasta que se igualen ([caso](../../../casos/chevrolet-tracker-18-p0171.md)). Ralentí normal con MAF bajo = MAF sucio: límpialo primero ([caso](../../../casos/mazda-3-2010-p0171.md)) | 🔧 / 🏪 |
| P0172 / P0175 | Mezcla demasiado rica (banco 1 / banco 2) | Sensor de temperatura del motor falso · válvula de purga del EVAP abierta · inyector que gotea · presión alta · filtro de aire tapado | Confirmar con el motor caliente y en lazo cerrado; comparar las temperaturas en un arranque en frío | 🔧 / 🏪 |
| P0101 | Caudal de aire (MAF) fuera de rango | MAF sucio · aire que entra después del MAF · filtro tapado | Limpiar el MAF con limpiador específico; revisar el ducto entre el MAF y el cuerpo de aceleración | 🔧 |
| P0102 / P0103 | Circuito del MAF bajo / alto | Conector o cableado · MAF dañado | Revisar el conector; ver si el dato MAF cambia al acelerar | 🔧 |
| P0087 | Presión del riel de combustible demasiado baja | Bomba de alta presión (inyección directa) · bomba del tanque o filtro · regulador o sensor de presión **[F21]** | Comparar en datos en vivo la presión del riel deseada con la real. Si la real queda muy por debajo, falta presión: no es la transmisión aunque "patine" ([caso](../../../casos/ford-focus-2014-p0087.md)) | 🏪 |
| P0400 / P0401 | Falla del EGR / flujo insuficiente | Conductos del EGR tapados de carbón · válvula EGR pegada · modulador de vacío, electroválvula o mangueras (EGR por vacío) **[F21]** | Darle vacío a la válvula EGR en ralentí: si el motor tiembla o se apaga, la válvula y sus conductos sirven; entonces revisar lo que le manda el vacío ([caso](../../../casos/geo-prizm-1996-p0401.md)) | 🔧 → 🏪 |
| P0191 | Sensor de presión del riel de combustible fuera de rango | Presión real alta o baja (bomba, regulador, filtro) · sensor · cableado · tanque casi vacío **[F21]** | Comparar la presión del sensor con un manómetro: si el manómetro marca bien y el sensor no, es el sensor | 🏪 |
| P0201–P0208 | Circuito del inyector del cilindro indicado (P0201 = cilindro 1) | Conector o cable del inyector · bobina del inyector abierta · driver de la computadora **[F21]** | Medir la resistencia del inyector y compararla con la de los demás; con una lámpara de prueba (noid) ver si el conector recibe pulsos al dar marcha | 🔧 → 🏪 |
| P0230 / P0627 | Circuito de control de la bomba de combustible | Relé o fusible de la bomba · cable rozado o tierra floja · bomba **[F21]** | Escuchar si la bomba zumba 2 s al poner la llave en ON; si no, revisar fusible y relé antes que la bomba | 🔧 → 🏪 |
| P0299 | Turbo con presión menor a la esperada | Manguera o intercooler fugando · válvula de descarga (wastegate) abierta o su control · turbo dañado · sensor de presión **[F21]** | Comparar la presión de turbo deseada con la real al acelerar; con el motor apagado, revisar a mano mangueras y abrazaderas del intercooler | 🏪 |
| P2463 | Filtro de partículas (DPF) con demasiado hollín (diésel) | Mucho ralentí o viajes cortos · regeneraciones interrumpidas · mangueras del sensor de presión del DPF · fugas de escape | Leer la carga de hollín en el escáner y comparar horas de motor con kilómetros. Revisar fugas y sensores; después, regeneración de servicio con escáner antes de cambiar el DPF. La potencia reducida y un P0299 pueden ser consecuencia del filtro tapado, no del turbo ([caso](../../../casos/chevrolet-silverado-2019-diesel-p2463.md)) | 🏪 |
| P0234 | Turbo con presión mayor a la permitida | Wastegate trabada cerrada · solenoide o manguera de control de la wastegate · sensor **[F21]** | El motor entra en modo de emergencia al acelerar fuerte; revisar que la varilla de la wastegate se mueva libre | 🏪 |
| P0106 | Presión del múltiple (MAP) fuera de rango | Manguera del MAP rota o tapada · fuga de vacío · conector suelto o cable rozado ([caso](../../../casos/peugeot-206-2006-sensor-map-desconectado.md)) · sensor | Con el motor apagado y la llave en ON, el MAP debe marcar igual que la presión barométrica | 🔧 |

## Encendido y fallos de cilindro

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0300 | Fallos de encendido aleatorios o en varios cilindros | Mezcla pobre (fuga de vacío) · combustible · encendido general · distribución | Si también hay P0171/P0174, arreglar primero la mezcla | 🔧 / 🏪 |
| P0301–P0308 | Fallo de encendido en el cilindro indicado (P0301 = cilindro 1) | Bujía · bobina o cable · inyector · compresión | Intercambiar bobina y bujía con otro cilindro: si el fallo se muda, era esa pieza. Si no se muda con nada, es mecánico **[F3]**. Si la bobina no tiene chispa pero sí le llega la orden de la computadora, es la bobina ([caso](../../../casos/chevrolet-spark-p0302.md)) | 🔧 → 🏪 |
| P0325–P0334 | Sensor de detonación (P0325–P0329 banco 1, P0330–P0334 banco 2) | Conector o cableado · sensor · par de apriete incorrecto del sensor | Revisar el conector; el sensor suele estar debajo del múltiple de admisión. Si el código es de "señal alta" con el motor cascabeleando, primero la gasolina y la carbonilla | 🏪 |
| P0351–P0358 | Circuito primario de la bobina indicada (P0351 = bobina A, del cilindro 1) | Conector o cable de la bobina · bobina · driver de la computadora **[F21]** | Suele venir con el P030x del mismo cilindro. Intercambiar la bobina con otro cilindro: si el código se muda, es la bobina; si no, el cableado | 🔧 → 🏪 |
| P0335 | Circuito del sensor de posición del cigüeñal | Sensor · cableado · rueda dentada dañada | Si al dar marcha el tacómetro marca 0 rpm y no arranca, el sensor no envía señal. Antes de cambiarlo, medir en el conector: referencia de 5 V y tierra. Si llegan y no hay pulsos, es el sensor ([caso](../../../casos/chevrolet-sonic-16-p0335.md)). Si la señal aparece al mover el arnés, es el conector ([caso](../../../casos/dodge-dakota-2004-p0335.md)). Si sale junto con otros códigos de circuito, revisar el arnés del motor antes que los sensores ([caso](../../../casos/hyundai-i10-se-apaga-cableado.md)) | 🏪 |
| P0336 | Señal del sensor del cigüeñal fuera de rango (intermitente) | Rueda reluctora dañada o con limalla pegada al sensor · conector · sensor **[F21]** | Sacar el sensor y limpiar la punta magnética; revisar el arnés si el motor se apaga en baches | 🏪 |
| P0340 | Circuito del sensor de posición del árbol de levas | Sensor · cableado · distribución corrida | Revisar el conector; si aparece con P0016, o en un Fiat con P1300, sospechar de la distribución y comprobar la puesta a punto antes de cambiar el sensor ([caso](../../../casos/fiat-palio-fire-fuera-de-tiempo-p1300.md)). Si el código sigue después de cambiar el sensor, medir los cables moviéndolos: los que pasan cerca del motor caliente se derriten por dentro ([caso](../../../casos/chevrolet-malibu-p0340.md)). Si el código es de plausibilidad y el sensor y sus cables están bien, ver la señal con osciloscopio: a la rueda del árbol de levas le puede faltar un diente o tener uno doblado ([caso](../../../casos/renault-duster-2013-sensor-arbol-levas.md)) | 🏪 |

## Distribución variable

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0010 / P0013 | Circuito del actuador (solenoide) del árbol de levas A / B, banco 1 | Conector o cable del solenoide del VVT · solenoide · aceite sucio que lo traba **[F21]** | Medir la resistencia del solenoide; activarlo con el escáner y oír el clic | 🔧 → 🏪 |
| P0011 / P0014 | Árbol de levas 'A' / 'B' demasiado adelantado o fuera de rango (banco 1) | Aceite bajo, sucio o de viscosidad incorrecta · válvula solenoide del VVT · distribución | Revisar nivel y estado del aceite antes que cualquier pieza. Comparar la posición deseada y la real de cada árbol de levas; si una queda lejos, activar su válvula y ver que se mueva: trabada puede medir la resistencia normal, y a veces no deja código ([caso](../../../casos/kia-picanto-2016-valvula-cvvt-escape.md)) | 🔧 → 🏪 |
| P0016–P0019 | Falta de correlación entre cigüeñal y árbol de levas (cada código es un banco o árbol) | Cadena estirada, banda corrida o tensor · sensor · válvula del VVT | Si apareció después de cambiar la banda o la cadena, revisar las marcas de distribución | 🏪 |

## Sondas de oxígeno y catalizador

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0420 / P0430 | Eficiencia del catalizador por debajo del límite (banco 1 / banco 2) | Fallos de encendido o mezcla fuera de rango · fuga de escape antes de la sonda trasera · sonda trasera lenta · catalizador agotado | En ese orden, antes de cambiar el catalizador **[F8]**. Grabación: si la sonda trasera copia a la delantera, el catalizador ya no almacena oxígeno | 🏪 |
| P0130 / P0133 | Circuito de la sonda O2 B1S1 / respuesta lenta | Sonda vieja · cableado · fuga de escape cerca de la sonda · mezcla pobre real (algunos Suzuki ponen P0130 en lugar de P0171) | Grabación a 2500 rpm: 8 o más cruces en 10 s. Antes de cambiar la sonda, revisa los ajustes: si están muy altos y bajan al acelerar, es una fuga de vacío ([caso](../../../casos/suzuki-swift-2008-p0130.md)) | 🔧 |
| P0137 / P0138 | Sonda O2 trasera (B1S2) con voltaje bajo / alto | Bajo: fuga de escape antes de la sonda (entra aire) · cableado · sonda. Alto: corto a voltaje · sonda **[F21]** | Antes de cambiar la sonda, buscar fugas en el escape delante de ella. Con la fuga reparada, la sonda vuelve a variar normal ([caso](../../../casos/toyota-camry-2005-p0137.md)) | 🔧 / 🏪 |
| P0135 / P0141 | Calentador de la sonda O2 B1S1 / B1S2 | Calentador quemado · fusible · cableado | Revisar el fusible y que lleguen 12 V al conector; medir la resistencia del calentador en la sonda: si está abierto, cambiarla. Si mide bien, activar el calentador con el escáner y ver si llega el mando de la computadora ([caso](../../../casos/fiat-siena-2006-p0135.md)) | 🔧 |
| P0030–P0038 / P0050–P0058 | Circuito de control del calentador de la sonda O2 (banco 1 / banco 2) | Mismo diagnóstico que P0135: fusible del calentador · cable o conector quemado junto al escape · sonda **[F21]** | Con la llave en ON, el conector debe recibir 12 V en un cable del calentador | 🔧 |
| P0150–P0161 | Los mismos códigos de sonda para el banco 2 (P0150 = como P0130, P0161 = como P0141) | Igual que su par del banco 1 | Solo los motores V tienen banco 2 | 🔧 |
| P2195 / P2196 | Sonda O2 delantera pegada en pobre / en rico | Casi siempre la mezcla es de verdad pobre o rica (fuga de vacío, presión de combustible) · sonda vieja | Revisar los ajustes de combustible: si también están muy altos o muy bajos, el problema es la mezcla, no la sonda | 🔧 / 🏪 |
| P2096 / P2097 | Ajuste de combustible después del catalizador demasiado pobre / rico | Fuga de escape cerca de la sonda trasera · mezcla fuera de rango · catalizador | Igual que P0137: primero fugas de escape, después mezcla | 🏪 |

## Emisiones evaporativas (EVAP)

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0455 / P0457 | Fuga grande / tapa del tanque floja o ausente | Tapa del tanque floja o con el sello dañado · manguera del EVAP suelta | Apretar la tapa hasta que haga clic. La luz no se apaga en el momento: el sistema debe repetir su prueba **[F9]** | 🔧 |
| P0442 / P0456 | Fuga pequeña / muy pequeña | Sello de la tapa · mangueras agrietadas · válvula de purga o de ventilación | Revisar la tapa primero; después, prueba de humo del EVAP. Si ya se cambiaron la tapa y las válvulas, busca la fuga arriba del tanque, en la brida de la bomba ([caso](../../../casos/hyundai-sonata-2011-p0442-p0456.md)) | 🔧 → 🏪 |
| P0441 / P0496 | Flujo de purga incorrecto / demasiado alto | Válvula de purga del canister trabada abierta o cerrada (una de las reparaciones más comunes **[F7]**) | Sin corriente, la válvula no debe dejar pasar vacío. En algunos modelos hay llamado a revisión (por ejemplo, Ford Focus, ver [marcas/ford](../marcas/ford.md)) | 🔧 |
| P0443 | Circuito de la válvula de purga | Conector o cable de la válvula · válvula en corto o abierta **[F21]** | Medir la resistencia de la válvula y revisar que llegue 12 V con la llave en ON | 🔧 |
| P0451–P0453 | Sensor de presión del tanque (EVAP) | Tapa del tanque mal puesta · mangueras · sensor (suele estar sobre el tanque o la bomba) **[F21]** | Con la tapa abierta el sensor debe marcar 0; si marca otra cosa, es el sensor | 🔧 → 🏪 |
| P0446 | Circuito de la válvula de ventilación | Válvula de ventilación (cerca del canister) · cableado · suciedad | Revisar el conector y si la válvula hace clic al activarla | 🏪 |
| P0440 | Falla del sistema EVAP | Cualquiera de las anteriores | Ver los demás códigos EVAP que acompañan | 🔧 → 🏪 |

## Temperatura y sensores de motor

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0128 | El refrigerante no llega a la temperatura del termostato | Termostato abierto (una de las reparaciones frecuentes **[F7]**) · sensor de temperatura | El motor tarda mucho en calentar o se queda debajo de 80 °C en carretera. Para descartar el sensor, mide la manguera superior del radiador con un termómetro infrarrojo: si marca lo mismo que el escáner, es el termostato ([caso](../../../casos/chevrolet-silverado-2014-2018-p0128.md)) | 🔧 / 🏪 |
| P0125 | El motor tarda demasiado en llegar a la temperatura de lazo cerrado | Termostato abierto · refrigerante bajo · sensor de temperatura **[F21]** | Mismo diagnóstico que P0128 | 🔧 / 🏪 |
| P0116 | Sensor de temperatura del motor fuera de rango | Termostato trabado · sensor que marca mal · conector **[F21]** | Con el motor frío de toda la noche, la temperatura del motor y la del aire deben coincidir (±5 °C) | 🔧 |
| P0217 | Sobrecalentamiento del motor | Refrigerante bajo o fuga · ventilador · termostato · bomba de agua · radiador tapado **[F21]** | Detenerse y apagar el motor: seguir manejando puede dañar la junta de culata. No abrir el radiador en caliente | 🏪 |
| P0480 / P0481 | Control del ventilador eléctrico 1 / 2 | Relé o fusible del ventilador · motor del ventilador · cableado **[F21]** | Activar el ventilador con el escáner o puentear el relé: si gira, el problema es el control | 🔧 → 🏪 |
| P0117 / P0118 | Circuito del sensor de temperatura del motor bajo / alto | Conector · cableado · sensor | Con el motor frío, el dato debe coincidir con la temperatura ambiente | 🔧 |
| P0112 / P0113 | Circuito del sensor de temperatura del aire bajo / alto | Sensor desconectado · cableado | Con el sensor desconectado se ven unos −40 °C: revisar el conector | 🔧 |
| P0122 / P0123 | Circuito del sensor de posición del acelerador bajo / alto | Conector · sensor · cuerpo de aceleración · masa de sensores que no llega desde la computadora | Ver si el dato sube parejo de 0 a 100 % al pisar despacio (con el motor apagado). Si salta al mover el arnés, es el cable ([caso](../../../casos/hyundai-i10-tps-cable-masa.md)); si llegan los 5 V y la masa y la señal no cambia, es el sensor ([caso](../../../casos/peugeot-206-p0123.md)). Si los dos sensores (P0123 y P0223) dan señal alta a la vez, medir en el conector los 5 V y la masa de sensores antes de cambiar el cuerpo: si la masa no llega con el cable bueno, es la computadora ([caso](../../../casos/seat-ibiza-2012-p1545-p0123.md)) | 🏪 |
| P0121 | Sensor del acelerador fuera de rango | Sensor desgastado (salta en un punto del recorrido) · cuerpo de aceleración sucio | Grabar el dato mientras se pisa despacio: no debe dar saltos | 🏪 |
| P2101 / P2111 / P2112 | Motor del cuerpo de aceleración: control / trabado abierto / trabado cerrado | Cuerpo de aceleración sucio o con carbón · motor o engranes del cuerpo · conector | Limpiar el cuerpo de aceleración y hacer el aprendizaje; si sigue, cuerpo de aceleración | 🔧 → 🏪 |
| P2122–P2138 | Sensor del pedal del acelerador (circuitos D/E y correlación) | Conector del pedal · pedal (sensor integrado) · masa o alimentación común de los dos sensores | Suele venir con potencia reducida; ver si el dato de los dos sensores del pedal sube parejo. Si los dos dan señal alta a la vez, falta algo común: medir 5 V y masa en el conector del pedal; con el cable bueno, la falla puede estar dentro de la computadora ([caso](../../../casos/seat-ibiza-2007-pedal-acelerador.md)) | 🏪 |
| P2135 | Los dos sensores del acelerador no coinciden | Cuerpo de aceleración electrónico · conector | Suele venir con potencia reducida (modo de emergencia) | 🏪 |

## Ralentí, velocidad, voltaje y computadora

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0505 / P0506 / P0507 | Control de ralentí / ralentí bajo / ralentí alto | Cuerpo de aceleración sucio · fuga de vacío (ralentí alto) · falta el aprendizaje de ralentí | Limpiar el cuerpo de aceleración y hacer el aprendizaje si la marca lo pide (por ejemplo, Nissan). Ralentí alto con el acelerador cerrado (0 %) = entra aire por otro lado: prueba de humo, sin olvidar las mangueras de la PCV detrás del motor ([caso](../../../casos/dodge-ram-2007-p0507.md)) | 🔧 / 💻 |
| P0500 | Sensor de velocidad del vehículo | Sensor · cableado · a veces el ABS que comparte la señal | El velocímetro falla o marca 0. En algunos autos usa otro sensor y marca bien: comparar con `SPEED` en el escáner. Sin velocidad, la dirección eléctrica puede ponerse dura ([caso](../../../casos/kia-picanto-2018-c1622-direccion-dura.md)) | 🏪 |
| P0501 / P0502 | Sensor de velocidad del vehículo fuera de rango / sin señal | Igual que P0500 | Igual que P0500 | 🏪 |
| P0504 / P0571 | Interruptor del freno: las dos señales no coinciden / circuito | Interruptor del pedal de freno desajustado o gastado · fusible · foco de freno fundido **[F21]** | Ver en datos en vivo si el estado del freno cambia al pisar; suele desactivar el control crucero | 🔧 |
| P0520–P0524 | Sensor o presión de aceite del motor | Nivel o viscosidad de aceite · sensor de presión · bomba de aceite o desgaste interno **[F21]** | Medir la presión con un manómetro mecánico: si es buena, es el sensor. Con el foco de aceite encendido, no manejar | 🔧 → 🏪 |
| P0562 / P0563 | Voltaje del sistema bajo / alto | Batería · bornes · alternador · regulador | Con el motor en marcha: 13.5–14.7 V | 🔧 |
| P0620–P0622 | Control del alternador (campo) | Conector del alternador · alternador · cableado | Medir el voltaje con el motor en marcha (13.5–14.7 V) | 🔧 → 🏪 |
| P0641 / P0651 / P0697 | Voltaje de referencia de 5 V de los sensores (A / B / C) abierto o en corto | Un sensor en corto que tumba la referencia · cable rozado **[F21]** | Suelen aparecer varios códigos de sensores a la vez: desconectar los sensores uno por uno hasta que vuelvan los 5 V ([caso](../../../casos/suzuki-swift-diesel-p0697.md)) | 🏪 |
| P0601 / P0606 | Error interno de la computadora (memoria / procesador) | Voltaje inestable · computadora dañada · software | Descartar primero batería y masas ([¿es la computadora?](pruebas.md#es-la-computadora)); después, agencia (reprogramación o cambio) | 🏪 |

## Transmisión automática

Antes de cualquier pieza: nivel y estado del aceite de la transmisión (color, olor a quemado, limaduras). Muchas fallas eléctricas aparecen por aceite bajo o sucio.

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0700 | La computadora de la transmisión pidió encender la luz | Hay un código guardado en la computadora de la transmisión | Leerla con un escáner que acceda a la transmisión: un ELM327 genérico normalmente no la ve | 🏪 |
| P0705 / P0706 | Sensor de rango (posición de la palanca, P-R-N-D) | Sensor desajustado o con humedad · conector · cable de la palanca **[F21]** | Ver en datos en vivo si la posición coincide con la palanca; síntomas: no arranca en P o no encienden las luces de reversa | 🏪 |
| P0710–P0713 | Sensor de temperatura del aceite de la transmisión | Conector o arnés · sensor · aceite bajo o quemado **[F21]** | Con todo frío, debe marcar parecido a la temperatura del motor | 🏪 |
| P0715 / P0717 | Sensor de velocidad de entrada (turbina) | Sensor · conector o arnés dañado · limaduras pegadas al sensor **[F21]** | Suele traer golpes fuertes al meter D o R, o la transmisión en modo de emergencia. Antes de aceptar una reconstrucción, revisar el arnés y los conectores del sensor ([caso](../../../casos/ford-fusion-2015-p0715-p0717.md)) | 🔧 → 🏪 |
| P0720 / P0722 | Sensor de velocidad de salida | Sensor · conector · aceite bajo **[F21]** | Puede venir con el velocímetro en 0 | 🏪 |
| P0730–P0736 | Relación de marcha incorrecta (P0731 = 1.ª … P0736 = reversa) | Aceite bajo o quemado · solenoide de cambio · desgaste interno (discos, bandas) **[F21]** | Si el aceite huele a quemado o trae limaduras, es desgaste interno: taller de transmisiones | 🏪 |
| P0740–P0744 | Embrague del convertidor de par (TCC) | Solenoide del TCC · aceite · convertidor **[F21]** | Síntoma típico: las rpm suben y bajan a velocidad constante en carretera | 🏪 |
| P0750–P0770 | Solenoide de cambio A, B, C, D o E | Aceite sucio · filtro tapado · solenoide · conector **[F21]** | Si el código vuelve con el auto parado apenas se mueve la palanca, es eléctrico ([caso](../../../casos/jeep-wrangler-jk-p0750.md)). Medir la resistencia de cada solenoide desde el conector y compararla con la de los demás; uno abierto delata la falla, aunque la pieza sea nueva ([caso](../../../casos/ford-camioneta-4r70w-p0750.md)). Si todos miden igual, antes de culpar a la computadora intercambiar dos cables de solenoide: si el código cambia, la falla sigue al solenoide ([caso](../../../casos/dodge-ram-1500-2006-p0750.md)) | 🏪 |
| P0746 / P0776 | Solenoide de control de presión A / B: no regula o quedó trabado en apagado | Aceite bajo, sucio o equivocado · solenoide o cuerpo de válvulas · conector o arnés · fuga interna de presión | Comparar la presión pedida con la real en un escáner que lea la transmisión. En una CVT que patina, no seguir manejando; en Nissan, ver [nissan](../marcas/nissan.md) | 🏪 |
| P0868 | Presión del aceite de la transmisión baja | Fuga y nivel bajo · bomba de la transmisión · sensor **[F21]** | Revisar nivel y fugas antes que nada | 🏪 |

## Comunicación entre módulos (U)

Los U0xxx dicen que un módulo dejó de "hablar" en la red CAN. Antes de culpar al módulo: batería (un voltaje bajo al arrancar los genera), fusibles del módulo, su tierra y su conector **[F21]**. Si aparecieron después de un arranque con cables o de cambiar la batería, bórralos y mira si vuelven.

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| U0001 / U0073 | Red CAN de alta velocidad / bus de comunicación apagado | Cable de la red en corto o abierto · un módulo que tumba la red · conector con humedad | Con la batería desconectada, entre los pines 6 y 14 del conector OBD2 debe haber unos 60 Ω | 🏪 |
| U0100 / U0101 | Sin comunicación con la computadora del motor / de la transmisión | Fusible o relé de la computadora · tierra · voltaje bajo · computadora | Si el motor arranca y anda normal, el problema es la red o el conector, no la computadora. Si otros módulos sí comunican, mide alimentación y tierra en el conector del módulo antes de cambiarlo ([caso](../../../casos/gmc-terrain-2016-u0101.md)). Después de un trabajo de carrocería o de un golpe, revisa que el conector esté bien encajado ([caso](../../../casos/ford-transit-u0100.md)) y las tierras ([caso](../../../casos/chevrolet-sonic-2016-u0100.md)) | 🏪 |
| U0121 | Sin comunicación con el módulo del ABS | Fusible del ABS · conector del módulo (humedad) · módulo | Suele encender las luces de ABS y control de tracción. Revisa primero los fusibles del módulo con el diagrama ([caso](../../../casos/chrysler-300-u0121.md)) | 🔧 → 🏪 |
| U0140 / U0155 | Sin comunicación con el módulo de carrocería / con el tablero | Fusible · tierra · módulo | Ver qué funciones fallan (luces, seguros, tablero) | 🏪 |

Los códigos **B** (carrocería), **C** (chasis: ABS, dirección) y casi todos los **P1xxx** cambian de significado según la marca. Las listas en internet que les dan una sola definición, sin decir de qué marca, no son confiables: búscalos en la información de la marca o dilo.
