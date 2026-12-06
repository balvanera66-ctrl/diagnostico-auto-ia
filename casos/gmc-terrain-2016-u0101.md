# GMC Terrain 2016: U0101

## Auto

- **Marca y modelo:** GMC Terrain
- **Año:** 2016
- **Motor:** —
- **Transmisión:** automática
- **Kilometraje:** —
- **Escáner usado:** escáner con acceso a todos los módulos

## Antes de la reparación

### Síntomas
Luz check engine encendida.

### Códigos
- **Guardados:** U0101 (sin comunicación con la computadora de la transmisión, TCM)
- **Pendientes:** —
- **Luz check engine:** encendida

### Freeze frame
—

### Datos en vivo
—

## Diagnóstico

### Qué se probó
1. Los demás módulos de la misma red sí comunicaban: era un módulo, no la red entera.
2. En el conector de la TCM, entre alimentación y tierra: 0 V. Con una tierra alterna seguía en 0; con una alimentación alterna daba 12 V. Faltaba la alimentación de batería.
3. El fusible tenía 12 V de los dos lados: el corte estaba entre el fusible y el conector.
4. Se midió continuidad mientras se movía el arnés, y se tiró suavemente del cable sospechoso. Al levantar la caja de fusibles, el cable "seguía saliendo": estaba cortado limpio dentro del arnés, junto con otros dos cables dañados, uno de comunicación.
5. Después de la reparación, en las líneas CAN del conector de la TCM: 120 Ω entre cada par (las resistencias terminales), y la forma de onda correcta con el osciloscopio.

### Lo que NO era
- La TCM: con la alimentación reparada, volvió a comunicar.
- La red CAN: los demás módulos comunicaban.

## Causa confirmada

Cable de alimentación de la TCM cortado dentro del arnés, al parecer por el golpe de alguna herramienta en un trabajo anterior.

## Reparación

- **Qué se hizo:** empalme de los cables dañados.
- **Costo aproximado:** —

## Verificación

El escaneo después de la reparación muestra comunicación con la TCM y ningún código.

## Fuente

Video de JustWingingIt: *GMC Terrain Lost Communication with TCM: Diagnosing DTC U0101*. <https://www.youtube.com/watch?v=GwxK9rOFynM>.
