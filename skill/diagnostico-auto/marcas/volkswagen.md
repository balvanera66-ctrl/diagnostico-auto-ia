# Volkswagen

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Jetta A4 / Clásico (2.0 L 8 válvulas) y Jetta A6 / Bora (2.5 L 5 cilindros)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Temperatura que salta, ventilador que no prende o no se apaga, arranque difícil en frío, consumo alto | **Sensor de temperatura del refrigerante** (ECT) defectuoso | Prueba de arranque en frío: tras una noche parado, `COOLANT_TEMP` debe coincidir con `INTAKE_TEMP` y la temperatura ambiente (±5 °C). Revisar también que el dato no salte en caliente | Sin verificar |
| P0171 | Sistema de ventilación del cárter (válvula PCV o mangueras de respiración) roto, que deja entrar aire falso | Ajustes altos en ralentí que bajan a 2500 rpm; revisar las mangueras del cárter y la válvula PCV. En el 2.5 L, la válvula PCV es una causa frecuente | Sin verificar |
| P0300 o P030x | Bobinas de encendido (bloque en el 2.0 L, una por cilindro en el 2.5 L) | Intercambiar la bobina (2.5 L) y ver si el fallo se muda de cilindro; revisar fallos por cilindro en el modo 06 | Sin verificar |
| P0441 / P0455 (EVAP) | Tapa del tanque o válvula de purga del canister | Revisar la tapa primero; después, que la válvula de purga cierre bien | Sin verificar |

## Jetta 2.0 L (2006–2010)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171 | Válvula PCV dañada que deja entrar aire sin medir | La revisión visual puede no mostrar nada. Prueba de humo en la admisión: sale humo por la válvula PCV | Confirmado: [caso](../../../casos/volkswagen-jetta-2006-2010-p0171.md) |

## Jetta 2.0 L (2012)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0300 con P0301, tironeo, check engine que parpadea, olor a gasolina | Cable de bujía dañado que da chispa débil | El contador de fallos por cilindro muestra que falla uno solo. Lámpara de chispa primero en la torre de la bobina y después en la punta del cable: si en la bobina la chispa es fuerte y en la punta del cable es débil, es el cable. Medir su resistencia no lo delata: falla con carga | Confirmado: [caso](../../../casos/volkswagen-jetta-2012-p0300-p0301.md) |

## Datos oficiales (NHTSA)

Datos de la NHTSA (mercado de EE. UU.), consultados el 1 de diciembre de 2026. Los llamados se citan como **[F4: campaña]** y las quejas como **[F5]** (ver [fuentes](../referencias/fuentes.md)). Un llamado aplica solo a ciertos números de serie: el dueño lo confirma con su VIN en la agencia.

### Jetta (2011–2018)

**Quejas [F5]:** 2623. El sistema **eléctrico** es el más reportado (27 %); después, motor (20 %), tren motriz (15 %) y combustible (11 %).

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 20V648000 | 2016–2018 | Los tornillos del riel de inyectores se pueden aflojar con el tiempo | Olor a gasolina en el cofre; riesgo de incendio. No manejar (🔴) |
| 15V028000 | 2014–2015 | Falla de un sello del sistema de inyección | Fuga y olor a gasolina; riesgo de incendio. No manejar (🔴) |
| 17V070000 | 2017 (motor 1.4) | Defecto de fundición del bloque que puede trabar el motor | Ruido de motor; el motor se puede trabar y bloquear las ruedas |
| 15V705000 | 2015–2016 | Se puede romper la leva que mueve la bomba de vacío del freno | El pedal de freno se pone duro y el auto tarda más en frenar |
| 14V182000 | 2014 (1.8 turbo automático) | Fugan los sellos entre el enfriador de aceite y la transmisión | Fuga de líquido de transmisión; riesgo de incendio |

## Boletines del fabricante (NHTSA)

Boletines técnicos, campañas de servicio y extensiones de garantía que el fabricante envió a la NHTSA **[F20]** (ver [fuentes](../referencias/fuentes.md)). Las **extensiones de garantía son programas de EE. UU.**: en otros países pregunta en la agencia con el VIN si aplican. La información técnica (qué falla, con qué código y cómo se repara) sirve en cualquier país.

### Jetta

| Boletín | Años | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10126874 | 2011–2012 (2.5 L) | Garantía de emisiones del sensor de presión del aire secundario extendida a 10 años / 120 000 millas, bajo condiciones específicas | Códigos del sistema de aire secundario |
| 10149887 | 2012–2014 | Extensión de garantía de la cadena de distribución y su tensor | Ruido de cadena al arrancar o códigos de correlación de distribución (P0016) |
| 10169141 | 2011–2014 | Extensión de garantía de la bomba de agua | Pérdida de refrigerante o sobrecalentamiento |
| 10198167 | 2013, 2014, 2016 y 2017 (motores CBFA y CCTA, 2.0 turbo) | Extensión de garantía del múltiple de admisión | Fallas de admisión en esos motores |
| 10037349 | 2011 | Extensión de garantía por problemas de arranque difícil en autos que ya tuvieron una campaña anterior | Arranque difícil |
