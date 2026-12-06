# Ford Transit (ambulancia): U0100

## Auto

- **Marca y modelo:** Ford Transit (adaptada como ambulancia)
- **Año:** —
- **Motor:** —
- **Transmisión:** automática
- **Kilometraje:** —
- **Escáner usado:** escáner con acceso a todos los módulos

## Antes de la reparación

### Síntomas
No daba marcha. Mensaje de falla del motor en el tablero. Había salido de un taller de carrocería, donde la subieron andando y ya no arrancó para bajar.

### Códigos
- **Guardados:** U0100 (sin comunicación con la computadora del motor, PCM)
- **Pendientes:** —
- **Luz check engine:** apagada al poner la llave (ver Diagnóstico)

### Freeze frame
—

### Datos en vivo
—

## Diagnóstico

### Qué se probó
1. El escáner se comunicaba con el ABS, pero no con la PCM.
2. En el fusible de la PCM no había voltaje. Como ese fusible lo energiza la propia PCM, se sospechó que la habían quemado soldando.
3. Al revisar el conector de la PCM, estaba metido solo a medias: lo habían desconectado en carrocería. Al encajarlo bien, la PCM volvió a comunicarse.
4. Seguía sin dar marcha y el tablero quedaba encendido sin llave. En carrocería habían dejado una pieza que goteaba refrigerante sobre la caja de fusibles: al sacar el relé mojado, el tablero se apagó.
5. La batería había quedado baja; con un arrancador de baterías, el motor encendió.

### Lo que NO era
- La PCM: estaba bien, solo desconectada.

## Causa confirmada

Conector de la PCM mal encajado después del trabajo de carrocería. Además, refrigerante goteando sobre un relé de la caja de fusibles, y la batería descargada.

## Reparación

- **Qué se hizo:** encajar bien el conector de la PCM, secar la caja de fusibles y el relé, y cargar la batería.
- **Costo aproximado:** —

## Verificación

El motor arrancó y todos los módulos se comunicaron. Señal útil de este modelo: con la PCM en línea, la luz check engine se enciende en cuanto se pone la llave en ON; si no se enciende, la PCM no está comunicando.

## Fuente

Video de Global Commerce CA: *Ford Transit T-250 U0100 No PCM communication! DON'T GET CAUGHT BY THIS! Applies to all vehicles!* <https://www.youtube.com/watch?v=SwQBuHHtstg>.
