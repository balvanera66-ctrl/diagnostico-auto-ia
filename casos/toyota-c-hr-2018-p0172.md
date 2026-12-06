# Toyota C-HR 2018: P0172

## Auto

- **Marca y modelo:** Toyota C-HR
- **Año:** 2018
- **Motor:** 1.2 L turbo, inyección directa
- **Transmisión:** —
- **Kilometraje:** unos 50 000 km
- **Escáner usado:** escáner con datos en vivo y osciloscopio

## Antes de la reparación

### Síntomas
Luz check engine encendida. Otro mecánico ya había limpiado los inyectores en baño ultrasónico, sin resultado.

### Códigos
- **Guardados:** P0172 (mezcla demasiado rica, banco 1)
- **Pendientes:** —
- **Luz check engine:** encendida

### Freeze frame
—

### Datos en vivo
Ajuste largo (LTFT): −34 % en ralentí y a 2500 rpm. Ajuste corto: cerca de 0 %. La presión del riel sigue a la deseada. MAF: 2.3 g/s en ralentí y sube normal al acelerar. Presión del múltiple normal.

## Diagnóstico

### Qué se probó
1. La presión del riel y el MAF estaban bien: no eran la causa.
2. Se comprobó la sonda A/F: al soltar una manguera de vacío, marcó pobre en el acto; al taparla, rico. La sonda respondía bien.
3. Con el osciloscopio en la señal del sensor de presión del riel, sincronizado con la chispa del cilindro 1: las caídas de presión de los inyectores 2 y 3 tenían mucha más turbulencia que las de 1 y 4.
4. Forma de onda de encendido secundario: los cilindros 2 y 3 mostraban mezcla rica; 1 y 4, normales.

### Lo que NO era
- Presión de combustible, MAF y MAP: normales.
- La sonda A/F: respondía bien a una mezcla pobre provocada.

## Causa confirmada

Inyectores de inyección directa de los cilindros 2 y 3 que entregaban combustible de más.

## Reparación

- **Qué se hizo:** cambio de los inyectores (por un juego usado de bajo kilometraje, porque los nuevos tardaban en llegar).
- **Costo aproximado:** —

## Verificación

Con los inyectores cambiados, los ajustes de combustible bajaron a lo normal y la luz no volvió.

## Fuente

Video de Ravi Fix: *How to troubleshoot P0172 system too rich fault in a GDI engine. Toyota C-HR*. <https://www.youtube.com/watch?v=KK0Zlr9Z8lo>.
