# Suzuki Swift 2008 1.3: P0130

## Auto

- **Marca y modelo:** Suzuki Swift
- **Año:** 2008
- **Motor:** 1.3 L 4 cilindros, con sensor de relación aire-combustible (banda ancha) antes del catalizador
- **Transmisión:** —
- **Kilometraje:** —
- **Escáner usado:** Launch CRT 711

## Antes de la reparación

### Síntomas
Luz check engine encendida y ralentí un poco alto, arriba de 900 rpm. Otro taller había leído el código y le dijo al dueño que necesitaba una sonda O2 nueva.

### Códigos
- **Guardados:** P0130 (circuito de la sonda O2, banco 1, sensor 1)
- **Pendientes:** —
- **Luz check engine:** encendida

### Freeze frame
—

### Datos en vivo
Motor a 60 °C, en lazo cerrado. Ajuste largo (LTFT) muy positivo, arriba de +13 %; ajuste corto negativo, tratando de compensar. Al acelerar, los ajustes bajaban casi a cero; al volver a ralentí, subían otra vez.

## Diagnóstico

### Qué se probó
1. Ajustes altos en ralentí que bajan al acelerar: señal clásica de fuga de vacío.
2. Se desconectó y tapó la manguera de vacío del servofreno: los ajustes quedaron cerca de cero.
3. Con la manguera conectada otra vez, al pisar el pedal de freno el ajuste corto subía a +25 % y el total a casi +40 %: la fuga crecía al pisar el freno.
4. El sensor de banda ancha seguía bien a la mezcla: marcaba pobre cuando crecía la fuga y volvía al punto ideal cuando la computadora compensaba.

### Lo que NO era
- Sonda O2 (sensor de banda ancha): respondía bien. El autor explica que este Suzuki pone un código de la sonda en lugar de P0171 cuando hay una mezcla pobre.

## Causa confirmada

Servofreno (booster) con fuga de vacío: entraba aire sin medir, más todavía al pisar el freno.

## Reparación

- **Qué se hizo:** se indicó cambiar el servofreno.
- **Costo aproximado:** —

## Verificación

La fuga se confirmó al tapar la manguera del servofreno (los ajustes volvieron a cero) y con la prueba del pedal. El video no muestra el cambio del servofreno.

## Fuente

Video de Ravi Fix: *P0130 O2 sensor code diagnosis on Suzuki Swift. Don't be misled by fault code. Vacuum leak detection*. <https://www.youtube.com/watch?v=GM1wbBP5JAo>.
