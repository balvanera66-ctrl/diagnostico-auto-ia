# Seat Ibiza 2007: no acelera, códigos del pedal del acelerador

## Auto

- **Marca y modelo:** Seat Ibiza
- **Año:** 2007
- **Motor:** gasolina, acelerador electrónico
- **Transmisión:** —
- **Kilometraje:** —
- **Escáner usado:** escáner con lectura de códigos y multímetro

## Antes de la reparación

### Síntomas
En el camino se le reventó una toma de agua del motor. La repararon y desde ahí el auto no acelera: enciende, pero aunque se pise el pedal a fondo se queda en ralentí. Luz EPC encendida. Otro mecánico ya había revisado el cuerpo de aceleración y la computadora sin resolverlo.

### Códigos
- **Guardados:** P0133, P1639, P0228 y P1634 (según el título del video). En el escáner, los del pedal del acelerador decían "señal demasiado grande" y "señal no plausible".
- **Pendientes:** —
- **Luz check engine:** EPC encendida

### Freeze frame
—

### Datos en vivo
—

## Diagnóstico

### Qué se probó
1. Por los códigos (los dos sensores del pedal con señal demasiado grande) se sospechó que faltaba la masa que comparten.
2. En el conector del pedal, con el contacto puesto: llegaban los 5 V de alimentación, pero en el cable que debía ser masa de sensores (masa de la computadora, no del chasis) había 4.8 V, y no había continuidad a masa.
3. El cable hasta la computadora estaba bien. Al abrir la computadora se encontró rota la pista del circuito impreso que lleva la masa de sensores a ese pin.

### Lo que NO era
- El pedal del acelerador: con la masa de vuelta funcionó el mismo pedal.
- El cableado entre el pedal y la computadora.

## Causa confirmada

Pista rota dentro de la computadora del motor: no llegaba la masa de sensores al pedal del acelerador, así que sus dos señales se iban arriba.

## Reparación

- **Qué se hizo:** se soldó la pista rota en la placa de la computadora.
- **Costo aproximado:** —

## Verificación

Con la computadora reparada llegó la masa al pedal, el auto aceleró normal, se borraron los códigos y la luz EPC se apagó después de un recorrido.

## Fuente

Video de diagnostico avanzado charlie gonzalez: *SEAT IBIZA 2007 no acelera, códigos P0133, P1639, P0228, P1634*. <https://www.youtube.com/watch?v=OAAj-V9fxgI>.
