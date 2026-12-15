# Fiat

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

El Palio y el Siena no se vendieron en EE. UU., así que no hay llamados a revisión ni quejas de la NHTSA para estos modelos.

## Palio y Siena (motor Fire, gasolina)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Código del sensor del árbol de levas junto con P1300 (adaptación de la rueda fónica); pierde fuerza andando y la recupera al apagar y volver a encender | Distribución corrida. **No es el sensor del árbol de levas** | Comprobar la puesta a punto con el primer pistón arriba y la herramienta del motor, antes de cambiar sensores: en el caso, la polea del árbol de levas estaba unos tres dientes corrida | Confirmado: [caso](../../../casos/fiat-palio-fire-fuera-de-tiempo-p1300.md) |
| P1300 que queda solo después de poner a punto la distribución, o después de cambiar la polea del cigüeñal (rueda fónica) | Falta el **aprendizaje de la rueda fónica** | Hacerlo con un escáner que tenga esa función, en un taller y con todo lo demás ya reparado (ver notas) | Confirmado: [caso](../../../casos/fiat-palio-fire-fuera-de-tiempo-p1300.md) |
| P0135 que vuelve siempre; la sonda delantera marca fija entre 0.4 y 0.5 V; en frío le cuesta acelerar | Calentador interno de la sonda abierto | En el conector, con el contacto puesto: 12 V en un cable del calentador. Con un multímetro entre los dos cables del calentador, activarlo desde el escáner: si el voltaje sube a casi el de la batería, la computadora y el cableado sí lo mandan. Después, medir la resistencia en la sonda: abierta = cambiar la sonda (la nueva medía 8.2 Ω) | Confirmado: [caso](../../../casos/fiat-siena-2006-p0135.md) |

**Notas del modelo:**
- **Fallo de encendido con P1300:** puede ser otra falla a la vez. En el caso venía de un inyector trabado, aparte de la distribución. Ubica el cilindro que falla y revisa su bujía, bobina e inyector. Con la luz parpadeando, no manejar.
- **Aprendizaje de la rueda fónica, como se hizo en el caso:** motor a 85 °C o más, activar la función en el escáner, acelerar de golpe hasta 5500–6000 rpm y soltar, de tres a cinco veces; apagar, esperar unos 5 minutos y comprobar que la luz no vuelve. Es exigente para el motor: no hacerlo con la distribución sin comprobar ni con un fallo de encendido presente.
