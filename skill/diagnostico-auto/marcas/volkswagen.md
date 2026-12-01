# Volkswagen

Fallas típicas reportadas en talleres. Todas están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Jetta A4 / Clásico (2.0 L 8 válvulas) y Jetta A6 / Bora (2.5 L 5 cilindros)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Temperatura que salta, ventilador que no prende o no se apaga, arranque difícil en frío, consumo alto | **Sensor de temperatura del refrigerante** (ECT) defectuoso | Prueba de arranque en frío: tras una noche parado, `COOLANT_TEMP` debe coincidir con `INTAKE_TEMP` y la temperatura ambiente (±5 °C). Revisar también que el dato no salte en caliente | Sin verificar |
| P0171 | Sistema de ventilación del cárter (válvula PCV o mangueras de respiración) roto, que deja entrar aire falso | Ajustes altos en ralentí que bajan a 2500 rpm; revisar las mangueras del cárter y la válvula PCV. En el 2.5 L, la válvula PCV es una causa frecuente | Sin verificar |
| P0300 o P030x | Bobinas de encendido (bloque en el 2.0 L, una por cilindro en el 2.5 L) | Intercambiar la bobina (2.5 L) y ver si el fallo se muda de cilindro; revisar fallos por cilindro en el modo 06 | Sin verificar |
| P0441 / P0455 (EVAP) | Tapa del tanque o válvula de purga del canister | Revisar la tapa primero; después, que la válvula de purga cierre bien | Sin verificar |
