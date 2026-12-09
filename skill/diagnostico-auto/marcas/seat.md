# Seat

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

Seat es del grupo Volkswagen y comparte motores y electrónica con VW: revisa también [volkswagen.md](volkswagen.md). Seat no vende autos en EE. UU., así que no hay llamados a revisión ni quejas de la NHTSA para sus modelos. Además de los códigos genéricos, salen códigos propios del grupo (P1xxx) y la luz **EPC**, que se enciende por fallas del acelerador electrónico.

## Ibiza (2007 y 2012, gasolina, acelerador electrónico)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| No acelera (se queda en ralentí o no pasa de unas 1500 rpm), luz EPC, y los dos sensores del pedal o de la mariposa con "señal demasiado grande" a la vez (P0123, P0223, P0228, P1545 y otros P16xx) | La computadora del motor no da la **masa de sensores** (y en el 2012, tampoco el mando del motor de la mariposa). **No es el pedal ni el cuerpo de aceleración** | Con el contacto puesto, medir en el conector del pedal o del cuerpo: 5 V, masa de sensores (la de la computadora, no la del chasis), señales y mando del motor. Si falta la masa con el cable bueno hasta la computadora, la falla está en la computadora. Prueba extra: dar masa desde fuera al pin de masa; si las señales se componen, el sensor está bien | Confirmado: [caso 2007](../../../casos/seat-ibiza-2007-pedal-acelerador.md) (pista rota dentro de la computadora, soldada) y [caso 2012](../../../casos/seat-ibiza-2012-p1545-p0123.md) (falla ubicada; el video no muestra la reparación) |

**Notas del modelo:** cuando dos sensores que comparten masa y alimentación dan a la vez "señal demasiado grande", lo probable es que falte la masa común, no que fallen los dos. En el caso de 2012 ya habían cambiado el cuerpo de aceleración sin resultado.
