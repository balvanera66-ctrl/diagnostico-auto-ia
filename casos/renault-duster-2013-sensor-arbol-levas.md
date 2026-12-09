# Renault Duster 2013: código del sensor de árbol de levas, cuesta arrancar en caliente

## Auto

- **Marca y modelo:** Renault Duster
- **Año:** 2013
- **Motor:** gasolina, con variador de fase en el árbol de levas
- **Transmisión:** —
- **Kilometraje:** —
- **Escáner usado:** escáner, multímetro, osciloscopio y cámara endoscópica

## Antes de la reparación

### Síntomas
Le cuesta arrancar en caliente, cuando ya lleva un rato andando, y pierde potencia. En frío arranca rápido.

### Códigos
- **Guardados:** circuito del captador de referencia del cilindro (sensor de árbol de levas), plausibilidad, activo. También: circuito abierto de la sonda de oxígeno 2 (después del catalizador) y uno de la carga de la batería.
- **Pendientes:** —
- **Luz check engine:** encendida

### Freeze frame
—

### Datos en vivo
—

## Diagnóstico

### Qué se probó
1. Conector del sensor de levas (tipo Hall, tres cables): 12 V de alimentación en el verde, masa en el marrón (25 mV), y la señal en el gris (12.4 V desconectado). Todo bien.
2. Con el osciloscopio, la señal del sensor de levas parecía estable, pero comparada con una de referencia le faltaba un pulso fino en cada vuelta: un diente de la rueda del árbol de levas no aparecía.
3. Se quitó el sensor y con una cámara endoscópica por el agujero se vio una de las láminas finas de la rueda (reluctor) del árbol de levas doblada.

### Lo que NO era
- El sensor de árbol de levas ni su cableado: alimentación, masa y señal estaban bien.

## Causa confirmada

Una lámina (diente) de la rueda del árbol de levas estaba doblada, así que el sensor no la leía y la computadora perdía la referencia del cilindro 1.

## Reparación

- **Qué se hizo:** se enderezó la lámina doblada por el agujero del sensor.
- **Costo aproximado:** —

## Verificación

Después, el osciloscopio mostró los cuatro pulsos (dos gruesos y dos finos) y el motor quedó parejo. En la prueba de carretera la luz check engine no volvió. Apareció un código del variador de fase del árbol de levas, que antes no podía salir sin la señal del sensor; el variador no tenía juego, pero quedó pendiente para el cliente.

## Fuente

Video de LABTEK Venezuela: *Renault Duster código sensor de árbol de levas, SOLUCIÓN*. <https://www.youtube.com/watch?v=XEJwKLXPZCs>.
