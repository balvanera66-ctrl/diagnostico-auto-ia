# Chevrolet

Fallas típicas reportadas en talleres. Todas están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Aveo (2008–2017, 1.6 L 4 cilindros)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171, ralentí inestable | Mangueras de vacío o de la ventilación del cárter (PCV) resecas o rotas | Ajustes altos en ralentí que bajan a 2500 rpm; revisar mangueras con el motor en marcha (spray de limpiador o prueba de humo) | Sin verificar |
| P0300 o P030x, tironeo al acelerar | Bobina de encendido (bloque de bobinas) o cables de bujía gastados | Intercambiar cables entre cilindros y ver si el fallo se muda; revisar fugas de corriente en los cables con el motor en marcha y a oscuras | Sin verificar |
| P0400 / P0401 | Válvula EGR o sus conductos tapados con carbón | Revisar la válvula y los conductos; limpiar y volver a leer | Sin verificar |
| Pérdida de anticongelante, sobrecalentamiento, P0128 | Carcasa del termostato de plástico agrietada o termostato trabado | Buscar fuga y residuos alrededor de la carcasa; ver si el motor llega a 85–105 °C | Sin verificar |

**Notas del modelo:**
- La mayoría de las versiones mide la carga con un **sensor MAP** y no con un MAF. Si no aparece el dato `MAF`, es normal: guíate por `INTAKE_PRESSURE`.
- El motor usa **banda de distribución**. Si el auto se apagó de golpe y no vuelve a arrancar, revisa la banda antes de dar marcha muchas veces.
