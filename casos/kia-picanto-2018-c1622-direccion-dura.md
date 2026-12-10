# Kia Picanto 1.2 2018: dirección dura, C1622

## Auto

- **Marca y modelo:** Kia Picanto
- **Año:** 2018
- **Motor:** 1.2 L gasolina
- **Transmisión:** automática
- **Kilometraje:** —
- **Escáner usado:** escáner con acceso a la dirección eléctrica (EPS), multímetro y osciloscopio

## Antes de la reparación

### Síntomas
La dirección está muy dura, hay que usar toda la mano para girar, y la luz de EPS no se apaga ni con el motor encendido. El auto andaba con la rueda de auxilio adelante a la derecha: había tenido un golpe de ese lado.

### Códigos
- **Guardados:** en el módulo de la dirección, C1622 (sensor de velocidad del vehículo, señal inválida). En la computadora del motor, uno de rango o rendimiento del sensor de velocidad del vehículo (en el audio se entiende "P2150").
- **Pendientes:** —
- **Luz check engine:** —

### Freeze frame
—

### Datos en vivo
- Módulo de la dirección, auto detenido: velocidad del vehículo 250 a 255 km/h.
- Computadora del motor, avanzando despacio: 0 km/h todo el tiempo, aunque el velocímetro del tablero marcaba casi 20 km/h.

## Diagnóstico

### Qué se probó
1. La dirección recibe la velocidad y las rpm por la red CAN desde la computadora del motor. Los 255 km/h son el valor que pone cuando no le llega una velocidad válida.
2. Con el código del motor borrado, la dirección se ablandaba unos minutos y después se volvía a bloquear.
3. Este auto no tiene ABS: el sensor de velocidad que lee la computadora del motor está en la rueda delantera derecha. El velocímetro del tablero usa otro sensor, por eso marcaba.
4. Siguiendo el cable del sensor desde la rueda: estaba roto, del lado del golpe.
5. En el conector, 12.6 V de referencia: el cableado hasta ahí estaba bien. El sensor (magnetorresistivo) medía unos 2.2 V en la escala de diodo en un sentido y 1.9 a 2.06 V en el otro.

### Lo que NO era
- El módulo ni el motor de la dirección.
- El sensor del velocímetro del tablero.

## Causa confirmada

El cable del sensor de velocidad de la rueda delantera derecha estaba roto por el golpe. La computadora del motor no recibía velocidad, la dirección recibía un valor inválido y se ponía dura por seguridad.

## Reparación

- **Qué se hizo:** se reparó (empalmó) el cable del sensor. El mecánico dijo que lo ideal sería cambiar el sensor.
- **Costo aproximado:** —

## Verificación

Con el osciloscopio, el sensor daba una señal cuadrada de unos 13 a 14 V (1 V de altura) al girar la rueda. En la computadora del motor la velocidad subió junto con la del tablero, sin códigos en el motor ni en la dirección; en la dirección la velocidad pasó de 255 a 0 km/h detenido y subía al avanzar. La luz de EPS se apagó y la dirección quedó suave.

## Fuente

Video de Giancarlo Agüero Silva: *Kia Picanto / falla EPS (dirección dura) / código C1622*. <https://www.youtube.com/watch?v=1N-xV3F6rvo>.
