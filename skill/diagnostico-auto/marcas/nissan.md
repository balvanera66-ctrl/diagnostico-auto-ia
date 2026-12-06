# Nissan

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Generales de la marca

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Ralentí alto o inestable después de limpiar el cuerpo de aceleración o desconectar la batería | Falta el **aprendizaje de ralentí** (Idle Air Volume Learning) | Hacer el procedimiento de aprendizaje del manual de servicio, con el motor caliente; si el ralentí se normaliza, era eso | Sin verificar |
| P0011 (sincronización de válvulas, banco 1) | Aceite bajo, sucio o de viscosidad incorrecta; después, la válvula solenoide del VVT | Revisar nivel y estado del aceite antes de cualquier pieza; cambiar aceite y volver a leer | Confirmado en el Altima 2014: el aceite sucio trabó el solenoide ([caso](../../../casos/nissan-altima-2014-p0011.md)) |

## Versa, March y Sentra con transmisión CVT (aprox. 2012 en adelante)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P17F0 / P17F1 (códigos de Nissan para la CVT), vibración o patinamiento al arrancar | Fluido CVT degradado o bajo, desgaste interno de la CVT o software desactualizado | Revisar nivel y estado del fluido (solo el fluido CVT original especificado); consultar en la agencia si hay actualización de software. Si persiste, diagnóstico de transmisión en taller especializado | Significado del código: sin verificar. La extensión de garantía de la CVT es fuente oficial **[F20: 10176204]** |

**Notas:** los códigos P17xx de Nissan son del fabricante. El ELM327 genérico puede leerlos si la computadora del motor los reporta, pero el diagnóstico completo de la CVT necesita un escáner con acceso al módulo de transmisión.

## Tsuru (motor 1.6 L)

**Antes de escanear:** confirma que el auto tenga el **conector OBD2 de 16 pines**. Algunas versiones usan el conector propio de Nissan, y un ELM327 no puede leerlas.

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Se apaga en caliente y no arranca hasta enfriarse (versiones con distribuidor) | Sensor de posición dentro del distribuidor | Ver si el tacómetro marca rpm al dar marcha cuando falla; si marca 0, el sensor no envía señal | Sin verificar |

## Sentra (2013–2018, 4 cilindros)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0171 con ralentí alto (unas 1000 rpm) | La manguera de vacío pequeña junto al cuerpo de aceleración, que va al múltiple de admisión, se agrieta | Quitar la cubierta del motor y revisarla con el motor en marcha: se ven las grietas y se oye la succión | Confirmado: [caso](../../../casos/nissan-sentra-2017-p0171.md) |

## Altima (2014, 2.5 L)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0011, arranca y se apaga al minuto; acelerado anda irregular y sin fuerza | Solenoide de distribución variable de **admisión** trabado por aceite sucio | El motor tiene tres solenoides iguales (bloqueo intermedio, admisión y escape): asegúrate de cuál cambias. Sacar el de admisión y darle corriente: si la bobina responde y la válvula no se mueve, está trabado. Sin código de circuito (P0075), la bobina está bien y la falla es mecánica | Confirmado: [caso](../../../casos/nissan-altima-2014-p0011.md) |

## Datos oficiales (NHTSA)

Datos de la NHTSA (mercado de EE. UU.), consultados el 1 de diciembre de 2026. Los llamados se citan como **[F4: campaña]** y las quejas como **[F5]** (ver [fuentes](../referencias/fuentes.md)). Un llamado aplica solo a ciertos números de serie: el dueño lo confirma con su VIN en la agencia.

### Versa (2012–2019)

**Quejas [F5]:** 1420. El **tren motriz** (la CVT, en la mayoría) es el sistema más reportado: 33 %. Bolsas de aire 22 %, motor 14 %. Esto respalda la sección de la CVT de arriba.

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 15V418000 | 2014 (sedán) | Con calor, el botón de encendido se puede atorar dentro de su carcasa | El motor se apaga solo andando, por la vibración del camino |
| 15V507000 | 2012–2015 | Una moldura de la consola puede atrapar el zapato del conductor | Cuesta pasar del acelerador al freno |

Además hay **9 llamados de bolsas de aire** en estos años, el número más alto de los modelos revisados: ante una luz de airbag, revisa con el VIN.

### Sentra (2013–2019)

**Quejas [F5]:** 2283. El **tren motriz** aparece en el **42 %** de las quejas; después, motor (16 %) y eléctrico (12 %).

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 16V485000 | 2016 (abril de 2016) | Un terminal del arnés del motor no hace buen contacto con la computadora (ECU) | No arranca, o se apaga andando; puede parecer falla de un sensor |

Además hay **6 llamados de bolsas de aire** en estos años.

## Boletines del fabricante (NHTSA)

Boletines técnicos, campañas de servicio y extensiones de garantía que el fabricante envió a la NHTSA **[F20]** (ver [fuentes](../referencias/fuentes.md)). Las **extensiones de garantía son programas de EE. UU.**: en otros países pregunta en la agencia con el VIN si aplican. La información técnica (qué falla, con qué código y cómo se repara) sirve en cualquier país.

### Versa y Sentra

| Boletín | Años | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10176204 | Versa 2012–2017, Sentra 2013–2017 | Garantía de la CVT extendida de 5 años / 60 000 millas a 7 años / 84 000 millas: la CVT y sus partes internas, el cuerpo de válvulas, el convertidor de par, el enfriador y la reprogramación del módulo | Temblor, patinamiento o falla de la CVT: confirma lo descrito en la sección de la CVT |
| 10246457 | 2018–2019 | Extensión de garantía de la CVT (programa con cupones) | Igual que la anterior, para estos años |
| 10152515 | Versa 2012–2016, Sentra 2013–2016 | Extensión de garantía para un tubo del sistema EVAP | Códigos EVAP |
| 10209067 | Sentra 2013–2016 | La sonda O2 trasera puede hacer corto a masa. Garantía de emisiones de esa sonda extendida a 20 años / 200 000 millas, con revisión anual del voltaje si el dueño la pide | Un corto en la sonda trasera puede ocultar otros códigos: después de repararla, volver a leer |
