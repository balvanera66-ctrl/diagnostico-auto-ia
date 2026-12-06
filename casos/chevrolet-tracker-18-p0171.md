# Chevrolet Tracker 1.8: P0171

## Auto

- **Marca y modelo:** Chevrolet Tracker (Trax en otros mercados)
- **Año:** —
- **Motor:** 1.8 L 4 cilindros
- **Transmisión:** —
- **Kilometraje:** —
- **Escáner usado:** escáner con datos en vivo del MAF, real y calculado

## Antes de la reparación

### Síntomas
Luz check engine encendida. Al sacar la varilla del aceite se oía una succión fuerte y el motor cambiaba de marcha.

### Códigos
- **Guardados:** P0171 (mezcla demasiado pobre, banco 1)
- **Pendientes:** —
- **Luz check engine:** encendida

### Freeze frame
—

### Datos en vivo
Ralentí, motor en marcha. Unidades tal como las muestra el escáner.

| Dato | Antes | Con la PCV tapada |
|---|---|---|
| MAF medido | 160 | 280 |
| MAF calculado (el que la computadora espera) | 230 | casi igual al medido |

## Diagnóstico

### Qué se probó
1. Comparar el MAF medido con el calculado: el medido era mucho menor. Había aire que entraba al motor sin pasar por el MAF.
2. Electroválvula del cánister: se desconectó y se tapó con el dedo. La diferencia siguió, así que no era ella.
3. Al sacar la varilla del aceite, el ruido de succión y el cambio en el motor apuntaron a la ventilación del cárter (PCV).
4. Con el motor apagado, se desconectó del lado de la admisión el tubo corrugado que viene de la PCV y se tapó la entrada (tapón de 6 mm). Al arrancar, el MAF medido y el calculado se fueron igualando solos.

### Lo que NO era
- Electroválvula del cánister: al anularla no cambió la diferencia.

## Causa confirmada

La válvula PCV dejaba pasar aire de más a la admisión, sin que lo midiera el MAF.

## Reparación

- **Qué se hizo:** cambio de la válvula PCV.
- **Costo aproximado:** —

## Verificación

Al anular la PCV, el MAF medido y el calculado se igualaron, y eso confirma la causa. El video dice que el cambio de la PCV resolvió la falla, pero no muestra los datos después de la reparación.

## Fuente

Video de Eurotaller Churich: *Chevrolet Tracker / Trax 1.8 P0171 SOLUTION!!!* <https://www.youtube.com/watch?v=QwUck3pQ8WE>.
