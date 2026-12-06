# Toyota

Datos de la NHTSA (mercado de EE. UU.), consultados el 1 de diciembre de 2026. Los llamados se citan como **[F4: campaña]** y las quejas como **[F5]** (ver [fuentes](../referencias/fuentes.md)). Un llamado aplica solo a ciertos números de serie: el dueño lo confirma con su VIN en la agencia.

## Corolla (2012–2019)

**Quejas de dueños [F5]:** 1891. Las **bolsas de aire** concentran el 40 % de las quejas; el tren motriz (10 %), lo eléctrico (8 %) y el control de velocidad (8 %) quedan muy por debajo. Pocas quejas de motor: si hay una falla de motor, conviene buscar primero causas comunes (mantenimiento, sensores) antes que un defecto del modelo.

**Llamados a revisión [F4]:**

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 20V012000 | 2019 (y otros modelos ampliados después) | La bomba de combustible puede fallar | El motor se apaga andando o no arranca |
| 18V901000 | 2019 (hatchback con CVT) | Las aspas de la bomba del convertidor de par se pueden soltar, sobre todo con mucha carga | El auto se apaga o pierde tracción, sobre todo a velocidad alta |

Además hay **6 llamados de bolsas de aire** en estos años: si el auto tiene una luz de airbag encendida, revisa con el VIN antes de cualquier diagnóstico.

## Yaris (2012–2018)

**Quejas de dueños [F5]:** solo 86 en siete años, el número más bajo de los modelos revisados. El 40 % son de bolsas de aire. No hay llamados de motor ni de transmisión en este periodo; sí **4 de bolsas de aire**.

## Camry (2005)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0137 | Fuga del tubo de escape antes de la sonda trasera | Revisar el escape delante de la sonda B1S2; con la fuga reparada, la sonda vuelve a variar normal | Confirmado: [caso](../../../casos/toyota-camry-2005-p0137.md) |

## C-HR (2018, 1.2 L turbo, inyección directa)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0172 con ajuste largo muy negativo (cerca de −34 %) y presión del riel, MAF y MAP normales | Inyectores de inyección directa que entregan combustible de más (en el caso, los de los cilindros 2 y 3) | Primero descartar la presión del riel, el MAF y la sonda A/F (al soltar una manguera de vacío debe marcar pobre al instante). Después, con osciloscopio (🏪): las caídas de presión del riel de cada inyector y la forma de onda de encendido de cada cilindro muestran cuáles están ricos. Limpiar los inyectores en baño ultrasónico no lo resolvió | Confirmado: [caso](../../../casos/toyota-c-hr-2018-p0172.md) |

## Boletines del fabricante (NHTSA)

Boletines técnicos, campañas de servicio y extensiones de garantía que el fabricante envió a la NHTSA **[F20]** (ver [fuentes](../referencias/fuentes.md)). Las **extensiones de garantía son programas de EE. UU.**: en otros países pregunta en la agencia con el VIN si aplican. La información técnica (qué falla, con qué código y cómo se repara) sirve en cualquier país.

### Corolla

| Boletín | Años | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10129976 | 2014–2018 (motor 2ZR-FE / 2ZR-FAE) | Procedimiento de reparación para **P2420** (válvula de conmutación de presión del EVAP trabada), cubierto por la garantía federal de emisiones | Check engine con P2420 |
