# Peugeot

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

El 206 no se vendió en EE. UU., así que no hay llamados a revisión ni quejas de la NHTSA para este modelo.

## 206 (gasolina, cuerpo de aceleración con cable)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Código del sensor de presión del múltiple (MAP) por circuito abierto, permanente; pierde potencia y no acelera bien, peor en frío | Conector del MAP suelto y cable rozado. **No es el sensor, ni las bujías, ni el cuerpo de aceleración** | Mirar si el conector está puesto en el sensor y seguir el cable: en el caso (1.4 de 2006) colgaba junto al semieje, con los cables pelados. Reparar el cable, pasarlo por su lugar y borrar | Confirmado: [caso](../../../casos/peugeot-206-2006-sensor-map-desconectado.md) |
| P0123; ralentí bien, pero al acelerar a fondo se queda y después tironea; el TPS marca fijo unos 5 V y 0 % aunque se pise | Sensor TPS con la pista abierta por dentro | Conector desconectado y contacto puesto: deben llegar los 5 V y la masa. Si llegan y la señal no cambia al abrir la mariposa, es el sensor. Con uno bueno, la señal sube pareja: en el caso, de 0.44 V cerrada a 3.8 V abierta | Confirmado: [caso](../../../casos/peugeot-206-p0123.md) |

**Notas del modelo:** en el caso del P0123, el cable de señal del TPS desconectado medía unos 10 V, y el mecánico lo dio por normal en este auto: no lo tomes como un corto sin comparar con el diagrama. Los dos autos tenían también un código de la sonda O2, que no era la causa de la pérdida de fuerza.
