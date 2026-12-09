# Renault

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

Renault no vende autos en EE. UU., así que no hay llamados a revisión ni quejas de la NHTSA para sus modelos. Los escáneres de Renault muestran sus propios códigos (DF…) además de los P genéricos.

## Duster (2013, gasolina)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Código del sensor de árbol de levas por plausibilidad; cuesta arrancar en caliente y pierde potencia | Una lámina (diente) de la rueda del árbol de levas doblada: el sensor no la lee. **No es el sensor** | Medir alimentación (12 V), masa y señal en el conector del sensor (tipo Hall, tres cables). Si están bien, ver la señal con osciloscopio y compararla con una de referencia: falta un pulso fino. Se confirma con una cámara endoscópica por el agujero del sensor | Confirmado: [caso](../../../casos/renault-duster-2013-sensor-arbol-levas.md) |

**Notas del modelo:** tiene variador de fase en el árbol de levas. Sin la señal del sensor de levas la computadora no puede vigilar el variador, así que un código del variador puede aparecer recién después de arreglar el sensor o la rueda.

## Logan / Symbol / Sandero (gasolina)

El mismo auto se vende con esos tres nombres según el país.

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Gira pero no arranca: sin chispa y sin pulso de inyectores a la vez, el cuerpo de aceleración sí se mueve, y el escáner lee los códigos pero no deja borrarlos | Computadora del motor bloqueada (protección), en el caso después de un falso contacto en el cableado | Descartar antes lo común a chispa e inyectores: rpm al dar marcha (sensor del cigüeñal), fusibles, alimentaciones y masas de la computadora, cableado e inmovilizador. Si todo está bien, la computadora se manda a revisar: en el caso se desbloqueó y reprogramó | Confirmado: [caso](../../../casos/renault-logan-no-arranca.md) |

**Notas del modelo:** usa una sola bobina para los cuatro cilindros. Según el autor del caso, estas computadoras son sensibles a las variaciones de voltaje: se bloquean para protegerse, y que no dejen borrar los códigos es la señal típica de ese bloqueo. Después de desconectar la batería, la radio pide su código.
