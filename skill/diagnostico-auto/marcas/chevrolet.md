# Chevrolet

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Aveo (2008–2017, 1.6 L 4 cilindros)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171, ralentí inestable | Mangueras de vacío o de la ventilación del cárter (PCV) resecas o rotas | Ajustes altos en ralentí que vuelven a lo normal a 2500 rpm; revisar mangueras con el motor en marcha (spray de limpiador o prueba de humo) | Sin verificar |
| P0300 o P030x, tironeo al acelerar | Bobina de encendido (bloque de bobinas) o cables de bujía gastados | Intercambiar cables entre cilindros y ver si el fallo se muda; revisar fugas de corriente en los cables con el motor en marcha y a oscuras | Sin verificar |
| P0400 / P0401 | Válvula EGR o sus conductos tapados con carbón | Revisar la válvula y los conductos; limpiar y volver a leer | Sin verificar |
| Pérdida de anticongelante, sobrecalentamiento, P0128 | Carcasa del termostato de plástico agrietada o termostato trabado | Buscar fuga y residuos alrededor de la carcasa; ver si el motor llega a 85–105 °C | Sin verificar |

**Notas del modelo:**
- La mayoría de las versiones mide la carga con un **sensor MAP** y no con un MAF. Si no aparece el dato `MAF`, es normal: guíate por `INTAKE_PRESSURE`.
- El motor usa **banda de distribución**. Si el auto se apagó de golpe y no vuelve a arrancar, revisa la banda antes de dar marcha muchas veces.

## Spark (motor de 4 cilindros, bobina doble)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0302 (u otro P030x), tironeo | Bobina con un devanado dañado: una de sus dos salidas (1-4 o 2-3) deja de dar chispa | Compresión pareja; lámpara de chispa sin chispa en ese cilindro; en el conector de la bobina llegan alimentación y pulsos. Si llegan los pulsos y no sale chispa, es la bobina | Confirmado: [caso](../../../casos/chevrolet-spark-p0302.md) |

## Sonic

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0335, tarda en arrancar, tacómetro en 0 rpm con el motor en marcha | Sensor de posición del cigüeñal sin señal | Con la llave en ON, en el conector llegan 5 V y tierra; al dar marcha no hay pulsos | Confirmado: [caso](../../../casos/chevrolet-sonic-16-p0335.md) |
| U0100, luces de freno y ABS encendidas y dirección dura de golpe (2016) | Terminal de tierra con falso contacto | Revisar y apretar las terminales de tierra antes que los módulos | Confirmado: [caso](../../../casos/chevrolet-sonic-2016-u0100.md) |

## Malibu

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0340 que sigue después de cambiar el sensor | Cables del sensor del árbol de levas derretidos por el calor del motor | Medir los 5 V y la tierra en el conector moviendo el arnés: si el voltaje salta, es el cable | Confirmado: [caso](../../../casos/chevrolet-malibu-p0340.md) |

## Tracker / Trax (1.8 L)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171 | Válvula PCV que deja pasar aire de más | En datos en vivo, el MAF medido queda muy por debajo del calculado. Tapar la entrada de la PCV en la admisión: si los dos valores se igualan, es la PCV. Una pista: al sacar la varilla del aceite se oye succión y el motor cambia | Confirmado: [caso](../../../casos/chevrolet-tracker-18-p0171.md) |

## Tracker (2002, V6 2.5 L)

Es la plataforma del Suzuki Grand Vitara, sin relación con la Tracker / Trax 1.8 L. Todo lo de esta sección sale de la hoja de GM para este modelo y motor **[F25]**: **no la uses en otro auto**, porque los números de las pruebas cambian.

### Qué mide cada prueba del modo 06

B1 y B2 son los bancos; S1 es la sonda delantera y S2 la trasera. El conector muestra el valor crudo: multiplícalo por la escala.

| Prueba | Qué mide | Código | Escala |
|---|---|---|---|
| 0x42, 0x43 | Desgaste del catalizador, B1 y B2 | P0420, P0430 | ÷ 65536 |
| 0x44 | Fuga pequeña del EVAP | P0442 | × 0.000047936 = mm² |
| 0x45 | Fuga grande del EVAP | P0455 | (valor − 32768) × 0.001912 = mmHg |
| 0x5C | Válvula de purga del EVAP | P0496 | × 0.001912 = mmHg |
| 0x47, 0x48 | Voltaje mínimo y máximo, B1S1 | P0131, P0132, P1132 | × 0.0390625 = mV |
| 0x53, 0x54 | Lo mismo, B2S1 | P0151, P0152 | × 0.0390625 = mV |
| 0x4A, 0x56 | Sonda sin actividad, B1S1 y B2S1 | P0134, P0154 | × 0.0390625 = mV |
| 0x49, 0x55 | Sonda lenta, B1S1 y B2S1 | P0133, P0153 | componente 0x00: ÷ 16384. El 0x01 es el periodo en ms, pero la hoja da escalas distintas para cada banco: no lo conviertas |
| 0x4C, 0x58 | Voltaje de la sonda trasera, B1S2 y B2S2 (componente 0x02 = voltaje mínimo) | P0137, P0138; P0156, P0158 | × 0.0390625 = mV |
| 0x59 | Voltaje de la sonda trasera, B2S2 | P0157 | × 0.0390625 = mV |
| 0x4E, 0x4F, 0x5A, 0x5B | Corriente del calentador: B1S1, B1S2, B2S1, B2S2 | P0135, P0141, P0155, P0161 | × 0.15625 = mA (la hoja no da la unidad; se deduce de su límite, 10 000) |
| 0x51 | Flujo de la EGR | P0401, P0402 | × 0.00061035 = mmHg |

Ejemplo: 0x58, componente 0x02, valor 12800 = 500 mV, con límite máximo de 500 mV: pasa justo en el límite.

### Cómo completar los monitores

Si salen INCOMPLETOS, o hay pruebas en `sin_resultado`, no es una falla: falta manejar en estas condiciones. Siempre dentro del límite de velocidad y sin mirar el escáner al conducir.

| Monitor | Condiciones |
|---|---|
| Catalizador | 70–130 km/h y 1750–3500 rpm estables, motor caliente |
| Sondas delanteras | 30–120 km/h y 1300–4000 rpm, al menos 20 s con el acelerador quieto |
| Sondas traseras | Soltar el acelerador unos segundos y dejar que el auto baje de velocidad solo |
| EGR | 50–130 km/h y 1600–3500 rpm |
| EVAP | Unos 13 minutos desde el arranque, 10–130 km/h, tanque sin llenar (menos de 56 L), aire de admisión entre −10 y 62 °C |

En la práctica: arrancar y manejar unos 15 minutos, luego varios minutos en carretera a 80–100 km/h con el acelerador quieto, y soltarlo por completo unas cuantas veces. Después, leer **sin borrar los códigos**: borrar reinicia todo.

### Códigos propios

| Código | Qué indica |
|---|---|
| P1132, P1152 | Sonda delantera (B1, B2) en corto con su calentador |
| P1450, P1451 | Sensor de presión barométrica |
| P1500 | Circuito de la señal de arranque |
| P1510 | Alimentación de respaldo de la computadora |

La computadora del motor también maneja la transmisión automática: sus códigos (P0705, P0741, P0751, P1875 y otros) salen en `leer_codigos_falla`. El ABS y el airbag son módulos aparte, y `escanear_modulos` no los alcanza en este auto (ISO 9141-2). Opciones:

- Un escáner multimarca o de Suzuki, entrando como Chevrolet Tracker o como Suzuki Grand Vitara.
- [SZ Viewer](https://malykh.com/soft/sz-viewer/), app para Suzuki que lee ABS y airbag por línea K con un ELM327. Su autor avisa que algunos clones "v1.5" no sirven y que, si el auto usa ISO 9141 antiguo, puede no conectar con algunos módulos. Sin probar en este modelo.

## Silverado 1500 (2014–2018)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0128 | Termostato trabado abierto | El motor no llega a unos 90 °C en datos en vivo; un termómetro infrarrojo en la manguera superior del radiador marca lo mismo (el sensor está bien) | Confirmado: [caso](../../../casos/chevrolet-silverado-2014-2018-p0128.md) |

## Silverado diésel (2019, Duramax)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P2463 (a veces con P0299), "potencia reducida" y "limpiando filtro de escape" | Filtro de partículas (DPF) saturado de hollín por mucho tiempo en ralentí | Comparar horas de motor con kilometraje: muchas horas para pocos km = mucho ralentí. Leer la carga de hollín en el escáner. Revisar fugas y sensores, y hacer una regeneración de servicio antes de cambiar el DPF o el turbo. Si queda potencia reducida sin códigos después, desconectar la batería unos 15 minutos | Confirmado: [caso](../../../casos/chevrolet-silverado-2019-diesel-p2463.md) |

**Notas del modelo:** si después de regenerar la carga de hollín sigue alta (en el caso, 66 %), puede ser ceniza, que no se quema: el DPF se tendrá que cambiar más adelante.

## Cruze (1.8 L)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0011 y P0016, traqueteo metálico unos segundos al arrancar en frío | Engranes (sprockets) de distribución variable con el seguro interno gastado | Empezar por aceite y filtro nuevos. Si hay traqueteo al arrancar en frío, sospecha de los engranes antes que del solenoide o del sensor del árbol de levas: en el caso, cambiar esas dos piezas no resolvió (🏪) | Confirmado: [caso](../../../casos/chevrolet-cruze-2012-p0011-p0016.md) |

## Impala (2014)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0455 | Tapa del tanque de repuesto genérico que no apoya en el sello del cuello de llenado | Revisar la tapa primero: que sea la correcta para el modelo y que asiente en el sello | Confirmado: [caso](../../../casos/chevrolet-impala-2014-p0455.md) |

## Datos oficiales (NHTSA)

Datos de la NHTSA (mercado de EE. UU.), consultados el 1 de diciembre de 2026. Los llamados se citan como **[F4: campaña]** y las quejas como **[F5]** (ver [fuentes](../referencias/fuentes.md)). Un llamado aplica solo a ciertos números de serie: el dueño lo confirma con su VIN en la agencia.

### Aveo (2008–2011 en EE. UU.)

En EE. UU. el Aveo se vendió hasta 2011; los años 2012–2017 del Aveo latinoamericano no tienen datos en la NHTSA. Es probable que sea la misma generación, pero verifica que el motor coincida.

**Quejas [F5]:** 475. Eléctrico 26 %, bolsas de aire 21 %, motor 21 %.

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 14V460000 | 2009–2010 | Líquido de frenos que no protege contra la corrosión de las válvulas del ABS | El pedal de freno baja más de lo normal o el auto frena menos. Va al mecánico (🏪) |

### Spark (2013–2019)

**Quejas [F5]:** 501. Tren motriz 25 %, motor 21 %, eléctrico 19 %. Sin llamados de motor o transmisión en este periodo; sí **3 de bolsas de aire**.

### Cruze (2011–2019)

**Quejas [F5]:** 3730. El **motor** aparece en el 34 % de las quejas; después, eléctrico (20 %) y tren motriz (18 %). 83 quejas mencionan incendio.

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 12V288000 | 2011–2012 | Aceite derramado (por ejemplo, después de un cambio de aceite) se junta en la tapa de abajo del motor, cerca de partes calientes, y se puede encender | Olor a aceite quemado o humo del cofre; riesgo de incendio |
| 20V668000 | 2018–2019 | Faltan tornillos en la tapa del acumulador del sistema arranque-parada de la transmisión | Fuga de aceite de transmisión; el auto puede perder tracción |

Además hay **7 llamados de bolsas de aire** en estos años.

## Boletines del fabricante (NHTSA)

Boletines técnicos, campañas de servicio y extensiones de garantía que el fabricante envió a la NHTSA **[F20]** (ver [fuentes](../referencias/fuentes.md)). Las **extensiones de garantía son programas de EE. UU.**: en otros países pregunta en la agencia con el VIN si aplican. La información técnica (qué falla, con qué código y cómo se repara) sirve en cualquier país.

### Cruze

| Boletín | Años | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10178406, 10163845 | 2011–2016 (1.4 L) | El diafragma de la válvula PCV, integrada en la tapa de válvulas, se puede agrietar y dejar entrar aire de más. El concesionario cambia la tapa de válvulas | Ralentí inestable y **P0171** (u otro código de aire). Explica un P0171 que una prueba de humo en la admisión puede no encontrar |
| 10166236 | 2016 | La válvula de purga del EVAP puede no cerrar del todo. Cobertura de 10 años / 120 000 millas | Ralentí inestable, tironeos o se apaga en ralentí, con check engine |
| 10079307 | 2011–2014 (1.4 L) | La bomba de agua puede fugar refrigerante; con el tiempo, el motor se sobrecalienta. Cobertura especial | Pérdida de refrigerante, aviso de motor caliente, potencia reducida |
| 10126056 | 2016 | Conexión floja del negativo de la batería a la masa | Se apaga andando, no arranca o enciende el check engine. Revisar la masa antes que sensores |
| 10159557 | 2018 | La bomba de combustible de alta presión se puede agrietar y fugar | 🔴 Olor a gasolina. Puede no arrancar, perder potencia o tracción |

### Spark

| Boletín | Años | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10079725, 10171424 | 2014–2015 (CVT) | Un cambio brusco puede dañar las poleas y la banda de la CVT. Reprogramación del módulo de transmisión y, si ya se dañó, cambio de transmisión sin costo | Primero empeora el manejo o los cambios; después, check engine, potencia reducida y pérdida de tracción |

## Llamados de Profeco (México)

Alertas oficiales **[F28]**, consultadas el 30 de diciembre de 2026 (ver [fuentes](../referencias/fuentes.md)). La reparación es sin costo **solo si el VIN está incluido**: dilo como posibilidad y pide confirmarlo en la agencia.

| Alerta | Modelo y años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 18/2023 | Trax 2019 y 2020 (13 535 autos) | Unión del brazo de control inferior delantero que se puede separar | 🔴 Dirección rara: la rueda delantera se mueve hacia el frente |

No se encontraron alertas de motor, frenos o transmisión para Aveo, Spark, Sonic, Cruze ni Malibu. El índice solo lista alertas de General Motors desde 2022: no concluyas que esos autos no tienen llamados.
