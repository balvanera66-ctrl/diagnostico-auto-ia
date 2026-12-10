# Fiat Siena Fire 2006: P0135 que vuelve siempre

## Auto

- **Marca y modelo:** Fiat Siena Fire
- **Año:** 2006
- **Motor:** 1.3 L 16 válvulas, gasolina
- **Transmisión:** —
- **Kilometraje:** —
- **Escáner usado:** escáner con prueba de actuadores y multímetro

## Antes de la reparación

### Síntomas
En las mañanas, en frío, le cuesta acelerar y se queda al arrancar, hasta que el motor calienta.

### Códigos
- **Guardados:** P0135 (circuito del calentador de la sonda de oxígeno, banco 1, sensor 1), permanente: se borraba, se daba una vuelta y volvía.
- **Pendientes:** —
- **Luz check engine:** encendida

### Freeze frame
—

### Datos en vivo
La sonda de oxígeno marcaba fija, sin oscilar, entre 0.4 y 0.5 V: el voltaje de referencia que pone la computadora.

## Diagnóstico

### Qué se probó
1. Conector de la sonda (cuatro cables), con el contacto puesto: 12 V en un cable blanco, 3.6 V en el otro blanco (el mando del calentador desde la computadora), masa en el gris y 0.46 V de referencia en el negro (señal). Todo bien.
2. Con el multímetro entre los dos cables blancos se activó el calentador desde el escáner: el voltaje pasó de unos 9 V a casi el de la batería. La computadora y el cableado sí mandaban el calentador.
3. Se sacó la sonda y se midió la resistencia entre los dos cables blancos (el calentador): circuito abierto.

### Lo que NO era
- La computadora ni el cableado: el mando del calentador funcionaba.

## Causa confirmada

El calentador interno de la sonda de oxígeno antes del catalizador estaba abierto, así que la sonda tardaba mucho en empezar a trabajar.

## Reparación

- **Qué se hizo:** se cambió la sonda por una genérica con los mismos colores de cables; su calentador medía 8.2 Ω.
- **Costo aproximado:** —

## Verificación

Con la sonda nueva, al arrancar empezó a oscilar ya con 75 °C de refrigerante, y con el motor sobre 90 °C oscilaba de forma pareja entre 0.1 y 0.9 V, igual en el escáner y en el multímetro. El video da el código por solucionado, pero no muestra una vuelta posterior para comprobar que no volvió.

## Fuente

Video de EmilioMotors: *Sensor de oxígeno del Fiat Siena Fire | Código P0135 solucionado*. <https://www.youtube.com/watch?v=T1eLCYyMkTc>.
