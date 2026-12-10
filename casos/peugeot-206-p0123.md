# Peugeot 206: P0123, se queda al acelerar fuerte

## Auto

- **Marca y modelo:** Peugeot 206
- **Año:** —
- **Motor:** gasolina, cuerpo de aceleración con cable y sensor TPS de tres cables
- **Transmisión:** —
- **Kilometraje:** —
- **Escáner usado:** escáner y multímetro

## Antes de la reparación

### Síntomas
En ralentí el motor anda estable y parejo. Al querer salir rápido, acelerando a fondo, el auto se queda y después pega un tirón.

### Códigos
- **Guardados:** P0123 (sensor de posición de la mariposa, voltaje alto). También uno de la sonda de oxígeno, que parecía por estar desconectada.
- **Pendientes:** —
- **Luz check engine:** encendida

### Freeze frame
—

### Datos en vivo
Motor encendido:

| Dato | Mariposa cerrada | Acelerador a fondo |
|---|---|---|
| Ángulo de la mariposa | 0 % | 0 % |
| Voltaje del TPS | 4.998 V | 4.998 V |

## Diagnóstico

### Qué se probó
1. Con el conector del TPS desconectado y el contacto puesto: 5 V de alimentación, unos 10 V en el cable de señal (el del medio) y continuidad a masa en el tercero. Todo como debe ser en este auto.
2. Con el conector puesto, midiendo el cable de señal por detrás: 10.94 V fijos aunque se abriera la mariposa del todo.
3. Con la alimentación y la masa bien y la señal sin cambiar, se concluyó que el sensor estaba abierto por dentro (la pista del potenciómetro).

### Lo que NO era
- El cableado ni la computadora: la alimentación y la masa llegaban bien al conector.

## Causa confirmada

El sensor TPS tenía la pista interna abierta, así que la computadora no sabía cuánto se abría la mariposa y la mezcla quedaba mal al acelerar.

## Reparación

- **Qué se hizo:** se cambió el sensor TPS (repuesto de marca, no original). Se ajustó el tornillo de tope de la mariposa para dejar unos 0.45 V con la mariposa cerrada.
- **Costo aproximado:** —

## Verificación

Con el sensor nuevo: 0.44 V con la mariposa cerrada y 3.8 V abierta del todo, subiendo y bajando parejo sin cortes, igual en el multímetro y en el escáner. Se borraron los dos códigos y no volvieron mientras se miraban los datos en vivo; en caliente, a 800 rpm, el TPS marcaba 0.5 V. El video no muestra una prueba en la calle.

## Fuente

Video de EmilioMotors: *Código de sensor TPS P0123 del Peugeot 206*. <https://www.youtube.com/watch?v=e4GNyfPYYn8>.
