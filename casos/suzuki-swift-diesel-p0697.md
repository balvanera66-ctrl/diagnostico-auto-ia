# Suzuki Swift diésel: P0697

## Auto

- **Marca y modelo:** Suzuki Swift
- **Año:** —
- **Motor:** diésel, con filtro de partículas (DPF)
- **Transmisión:** —
- **Kilometraje:** —
- **Escáner usado:** escáner con datos en vivo y multímetro

## Antes de la reparación

### Síntomas
Luces de check engine y de control de tracción encendidas. Un poco de jaloneo.

### Códigos
- **Guardados:** P0697 (referencia de voltaje C de los sensores), actual: volvía en cuanto se borraba. También había un código de comunicación con el sensor de ángulo del volante y antes un código del sensor de presión del DPF, que el dueño había borrado.
- **Pendientes:** —
- **Luz check engine:** encendida

### Freeze frame
—

### Datos en vivo
La presión diferencial del DPF sí variaba en el escáner.

## Diagnóstico

### Qué se probó
1. Un código de referencia de voltaje casi siempre significa que se perdió la alimentación de 5 V que comparten varios sensores, o que un sensor la está jalando a tierra.
2. Se desconectaron uno por uno los sensores con 5 V. Con el sensor de presión del DPF desconectado, el código de referencia se fue (apareció en su lugar el código del sensor del DPF). Al conectarlo, volvió.
3. Con el multímetro en el conector del sensor del DPF: la alimentación marcaba 5 V desconectado, pero bajaba a unos 3.5 V al conectar el sensor. El sensor estaba jalando la referencia.

### Lo que NO era
—

## Causa confirmada

Sensor de presión diferencial del filtro de partículas (DPF) dañado: al conectarlo bajaba la referencia de 5 V que compartían otros sensores.

## Reparación

- **Qué se hizo:** cambio del sensor de presión del DPF.
- **Costo aproximado:** —

## Verificación

Con el sensor nuevo, la alimentación se quedó en 5 V y la señal en unos 0.5 V. La luz de control de tracción se apagó sola al arrancar, los códigos se borraron y no volvieron después de varios arranques.

## Fuente

Video de CRMAutodiag: *Suzuki Swift P0697 sensor reference voltage C*. <https://www.youtube.com/watch?v=Sa8rKQt83SY>.
