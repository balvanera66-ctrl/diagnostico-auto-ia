# Kia Picanto 1.0 2016: ralentí inestable y se apaga, sin códigos

## Auto

- **Marca y modelo:** Kia Picanto
- **Año:** 2016
- **Motor:** 1.0 L 3 cilindros, gasolina, con variador de fase (CVVT) en admisión y escape
- **Transmisión:** —
- **Kilometraje:** unos 70 000 km
- **Escáner usado:** escáner con datos en vivo y gráficos, multímetro y fuente regulada

## Antes de la reparación

### Síntomas
Ralentí muy inestable, pierde potencia y se apaga. Peor en frío, y al prender el aire acondicionado o las luces. El dueño contó que le habían hecho algún trabajo en los árboles de levas o la distribución, sin dar detalles.

### Códigos
- **Guardados:** ninguno
- **Pendientes:** ninguno
- **Luz check engine:** —

### Freeze frame
—

### Datos en vivo
Motor en marcha, ralentí:

| Dato | Deseada | Real |
|---|---|---|
| Posición de la leva de admisión | 27.5° | 26 a 27.9° |
| Posición de la leva de escape | −12.5° | +10.3 a +10.9° |

## Diagnóstico

### Qué se probó
1. En los datos en vivo, la leva de admisión seguía a la deseada, pero la de escape estaba en positivo cuando debía estar en −12.5°: unos 23° de diferencia.
2. Resistencia de las dos válvulas de control de aceite (OCV) del variador: 8.2 Ω cada una. Bien las dos.
3. Activación con una fuente regulada (13 V, límite de 2 A): la de admisión hacía clic; la de escape consumía 1.2 A pero no se movía.

### Lo que NO era
- La resistencia de la bobina de la válvula: medía igual que la buena.

## Causa confirmada

La válvula de control de aceite (OCV) del variador del árbol de levas de escape estaba trabada: tenía la bobina bien pero no se movía, así que la leva de escape quedaba fuera de la posición que pedía la computadora.

## Reparación

- **Qué se hizo:** se cambió la OCV de escape por una original (8.2 Ω, se probó con la fuente antes de montarla).
- **Costo aproximado:** —

## Verificación

Después, la leva de escape marcaba −12.2° con −12.5° deseados, y la de admisión 27.4° con 27.5°. El ralentí mejoró mucho y se mantuvo con el aire y las luces encendidos. Seguía sin códigos. Quedaron pendientes la prueba en la calle y, según el mecánico, el aprendizaje de la válvula; el video no los muestra.

## Fuente

Video de CESTA: *Kia Picanto con una falla complicada* (Kia Picanto con falla de marcha mínima y pérdida de potencia). <https://www.youtube.com/watch?v=V4-62nmGpgE>.
