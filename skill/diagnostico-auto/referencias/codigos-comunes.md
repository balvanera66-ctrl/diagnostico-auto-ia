# Guía de los códigos más comunes

Busca el código con Ctrl+F (o lee la sección del sistema). Las citas **[F…]** están en [fuentes.md](fuentes.md). La definición de cada código es la estándar **[F6]**; las causas sin cita son conocimiento general de taller.

**Veredicto más probable:** 💻 se resuelve con el escáner · 🔧 lo resuelves tú · 🏪 va al mecánico (ver [escaner-o-mecanico](escaner-o-mecanico.md)). Es una orientación: lo decide la prueba, no el código.

**Lo que más se repara, en orden** **[F7]**: catalizador, sonda O2, bobinas y bujías, MAF, tapa del tanque, válvula de purga del EVAP, bobinas, inyectores, termostato y reprogramación de la computadora. Antes de culpar a una pieza cara, descarta las de esta lista que sean más baratas.

**Circuito "bajo" o "alto"** (*Low / High*): casi siempre significa un cable cortado o en corto, un conector suelto o el sensor muerto, no una falla del sistema que mide. Revisa primero el conector y el cableado.

## Mezcla y combustible

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0171 / P0174 | Mezcla demasiado pobre (banco 1 / banco 2) | Fuga de vacío o de la PCV · MAF sucio · presión de combustible baja · inyectores tapados | Ajustes altos en ralentí que bajan a 2500 rpm = fuga de vacío; altos en todo el rango = combustible o MAF. Si el escáner muestra el MAF calculado, compáralo con el medido: si el medido es mucho menor, entra aire sin medir. Tapa una por una las entradas sospechosas (PCV, cánister) hasta que se igualen ([caso](../../../casos/chevrolet-tracker-18-p0171.md)) | 🔧 / 🏪 |
| P0172 / P0175 | Mezcla demasiado rica (banco 1 / banco 2) | Sensor de temperatura del motor falso · válvula de purga del EVAP abierta · inyector que gotea · presión alta · filtro de aire tapado | Confirmar con el motor caliente y en lazo cerrado; comparar las temperaturas en un arranque en frío | 🔧 / 🏪 |
| P0101 | Caudal de aire (MAF) fuera de rango | MAF sucio · aire que entra después del MAF · filtro tapado | Limpiar el MAF con limpiador específico; revisar el ducto entre el MAF y el cuerpo de aceleración | 🔧 |
| P0102 / P0103 | Circuito del MAF bajo / alto | Conector o cableado · MAF dañado | Revisar el conector; ver si el dato MAF cambia al acelerar | 🔧 |
| P0087 | Presión del riel de combustible demasiado baja | Bomba de alta presión (inyección directa) · bomba del tanque o filtro · regulador o sensor de presión **[F21]** | Comparar en datos en vivo la presión del riel deseada con la real. Si la real queda muy por debajo, falta presión: no es la transmisión aunque "patine" ([caso](../../../casos/ford-focus-2014-p0087.md)) | 🏪 |
| P0400 / P0401 | Falla del EGR / flujo insuficiente | Conductos del EGR tapados de carbón · válvula EGR pegada · modulador de vacío, electroválvula o mangueras (EGR por vacío) **[F21]** | Darle vacío a la válvula EGR en ralentí: si el motor tiembla o se apaga, la válvula y sus conductos sirven; entonces revisar lo que le manda el vacío ([caso](../../../casos/geo-prizm-1996-p0401.md)) | 🔧 → 🏪 |
| P0106 | Presión del múltiple (MAP) fuera de rango | Manguera del MAP rota o tapada · fuga de vacío · sensor | Con el motor apagado y la llave en ON, el MAP debe marcar igual que la presión barométrica | 🔧 |

## Encendido y fallos de cilindro

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0300 | Fallos de encendido aleatorios o en varios cilindros | Mezcla pobre (fuga de vacío) · combustible · encendido general · distribución | Si también hay P0171/P0174, arreglar primero la mezcla | 🔧 / 🏪 |
| P0301–P0308 | Fallo de encendido en el cilindro indicado (P0301 = cilindro 1) | Bujía · bobina o cable · inyector · compresión | Intercambiar bobina y bujía con otro cilindro: si el fallo se muda, era esa pieza. Si no se muda con nada, es mecánico **[F3]** | 🔧 → 🏪 |
| P0325 | Circuito del sensor de detonación | Conector o cableado · sensor | Revisar el conector; el sensor suele estar debajo del múltiple de admisión | 🏪 |
| P0335 | Circuito del sensor de posición del cigüeñal | Sensor · cableado · rueda dentada dañada | Si al dar marcha el tacómetro marca 0 rpm y no arranca, el sensor no envía señal. Antes de cambiarlo, medir en el conector: referencia de 5 V y tierra. Si llegan y no hay pulsos, es el sensor ([caso](../../../casos/chevrolet-sonic-16-p0335.md)). Si la señal aparece al mover el arnés, es el conector ([caso](../../../casos/dodge-dakota-2004-p0335.md)) | 🏪 |
| P0340 | Circuito del sensor de posición del árbol de levas | Sensor · cableado · distribución corrida | Revisar el conector; si aparece con P0016, sospechar de la distribución. Si el código sigue después de cambiar el sensor, medir los cables moviéndolos: los que pasan cerca del motor caliente se derriten por dentro ([caso](../../../casos/chevrolet-malibu-p0340.md)) | 🏪 |

## Distribución variable

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0011 | Árbol de levas 'A' demasiado adelantado o fuera de rango (banco 1) | Aceite bajo, sucio o de viscosidad incorrecta · válvula solenoide del VVT · distribución | Revisar nivel y estado del aceite antes que cualquier pieza | 🔧 → 🏪 |
| P0016 | Falta de correlación entre cigüeñal y árbol de levas | Cadena estirada, banda corrida o tensor · sensor · válvula del VVT | Si apareció después de cambiar la banda o la cadena, revisar las marcas de distribución | 🏪 |

## Sondas de oxígeno y catalizador

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0420 / P0430 | Eficiencia del catalizador por debajo del límite (banco 1 / banco 2) | Fallos de encendido o mezcla fuera de rango · fuga de escape antes de la sonda trasera · sonda trasera lenta · catalizador agotado | En ese orden, antes de cambiar el catalizador **[F8]**. Grabación: si la sonda trasera copia a la delantera, el catalizador ya no almacena oxígeno | 🏪 |
| P0130 / P0133 | Circuito de la sonda O2 B1S1 / respuesta lenta | Sonda vieja · cableado · fuga de escape cerca de la sonda | Grabación a 2500 rpm: 8 o más cruces en 10 s | 🔧 |
| P0137 / P0138 | Sonda O2 trasera (B1S2) con voltaje bajo / alto | Bajo: fuga de escape antes de la sonda (entra aire) · cableado · sonda. Alto: corto a voltaje · sonda **[F21]** | Antes de cambiar la sonda, buscar fugas en el escape delante de ella. Con la fuga reparada, la sonda vuelve a variar normal ([caso](../../../casos/toyota-camry-2005-p0137.md)) | 🔧 / 🏪 |
| P0135 / P0141 | Calentador de la sonda O2 B1S1 / B1S2 | Calentador quemado · fusible · cableado | Medir la resistencia del calentador o revisar el fusible | 🔧 |

## Emisiones evaporativas (EVAP)

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0455 / P0457 | Fuga grande / tapa del tanque floja o ausente | Tapa del tanque floja o con el sello dañado · manguera del EVAP suelta | Apretar la tapa hasta que haga clic. La luz no se apaga en el momento: el sistema debe repetir su prueba **[F9]** | 🔧 |
| P0442 / P0456 | Fuga pequeña / muy pequeña | Sello de la tapa · mangueras agrietadas · válvula de purga o de ventilación | Revisar la tapa primero; después, prueba de humo del EVAP. Si ya se cambiaron la tapa y las válvulas, busca la fuga arriba del tanque, en la brida de la bomba ([caso](../../../casos/hyundai-sonata-2011-p0442-p0456.md)) | 🔧 → 🏪 |
| P0441 / P0496 | Flujo de purga incorrecto / demasiado alto | Válvula de purga del canister trabada abierta o cerrada (una de las reparaciones más comunes **[F7]**) | Sin corriente, la válvula no debe dejar pasar vacío. En algunos modelos hay llamado a revisión (por ejemplo, Ford Focus, ver [marcas/ford](../marcas/ford.md)) | 🔧 |
| P0446 | Circuito de la válvula de ventilación | Válvula de ventilación (cerca del canister) · cableado · suciedad | Revisar el conector y si la válvula hace clic al activarla | 🏪 |
| P0440 | Falla del sistema EVAP | Cualquiera de las anteriores | Ver los demás códigos EVAP que acompañan | 🔧 → 🏪 |

## Temperatura y sensores de motor

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0128 | El refrigerante no llega a la temperatura del termostato | Termostato abierto (una de las reparaciones frecuentes **[F7]**) · sensor de temperatura | El motor tarda mucho en calentar o se queda debajo de 80 °C en carretera. Para descartar el sensor, mide la manguera superior del radiador con un termómetro infrarrojo: si marca lo mismo que el escáner, es el termostato ([caso](../../../casos/chevrolet-silverado-2014-2018-p0128.md)) | 🔧 / 🏪 |
| P0117 / P0118 | Circuito del sensor de temperatura del motor bajo / alto | Conector · cableado · sensor | Con el motor frío, el dato debe coincidir con la temperatura ambiente | 🔧 |
| P0113 | Circuito del sensor de temperatura del aire alto | Sensor desconectado · cableado | Con el sensor desconectado se ven unos −40 °C: revisar el conector | 🔧 |
| P0122 / P0123 | Circuito del sensor de posición del acelerador bajo / alto | Conector · sensor · cuerpo de aceleración | Ver si el dato sube parejo de 0 a 100 % al pisar despacio (con el motor apagado) | 🏪 |
| P2135 | Los dos sensores del acelerador no coinciden | Cuerpo de aceleración electrónico · conector | Suele venir con potencia reducida (modo de emergencia) | 🏪 |

## Ralentí, velocidad, voltaje y computadora

| Código | Qué significa | Causas, en orden | Prueba clave | Veredicto |
|---|---|---|---|---|
| P0505 / P0506 / P0507 | Control de ralentí / ralentí bajo / ralentí alto | Cuerpo de aceleración sucio · fuga de vacío (ralentí alto) · falta el aprendizaje de ralentí | Limpiar el cuerpo de aceleración y hacer el aprendizaje si la marca lo pide (por ejemplo, Nissan). Ralentí alto con el acelerador cerrado (0 %) = entra aire por otro lado: prueba de humo, sin olvidar las mangueras de la PCV detrás del motor ([caso](../../../casos/dodge-ram-2007-p0507.md)) | 🔧 / 💻 |
| P0500 | Sensor de velocidad del vehículo | Sensor · cableado · a veces el ABS que comparte la señal | El velocímetro falla o marca 0 | 🏪 |
| P0562 / P0563 | Voltaje del sistema bajo / alto | Batería · bornes · alternador · regulador | Con el motor en marcha: 13.5–14.7 V | 🔧 |
| P0601 / P0606 | Error interno de la computadora (memoria / procesador) | Voltaje inestable · computadora dañada · software | Descartar primero batería y masas; después, agencia (reprogramación o cambio) | 🏪 |
| P0700 | La computadora de la transmisión pidió encender la luz | Hay un código guardado en la computadora de la transmisión | Leerla con un escáner que acceda a la transmisión: un ELM327 genérico normalmente no la ve | 🏪 |
