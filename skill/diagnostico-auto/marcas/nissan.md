# Nissan

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Generales de la marca

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Ralentí alto o inestable después de limpiar el cuerpo de aceleración o desconectar la batería | Falta el **aprendizaje de ralentí** (Idle Air Volume Learning) | Hacer el procedimiento de aprendizaje del manual de servicio, con el motor caliente; si el ralentí se normaliza, era eso | Sin verificar |
| P0011 (sincronización de válvulas, banco 1) | Aceite bajo, sucio o de viscosidad incorrecta; después, la válvula solenoide del VVT | Revisar nivel y estado del aceite antes de cualquier pieza; cambiar aceite y volver a leer | Confirmado en el Altima 2014: el aceite sucio trabó el solenoide ([caso](../../../casos/nissan-altima-2014-p0011.md)) |

**Versa, March o Tiida 2017 y 2018 que se apaga andando:** antes de cambiar bomba o sensores, revisa el switch de encendido (ver [llamados de Profeco](#llamados-de-profeco-méxico)).

## Versa, March y Sentra con transmisión CVT (aprox. 2012 en adelante)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P17F0 / P17F1 (códigos de Nissan para la CVT), vibración o patinamiento al arrancar | Fluido CVT degradado o bajo, desgaste interno de la CVT o software desactualizado | Revisar nivel y estado del fluido (solo el fluido CVT original especificado); consultar en la agencia si hay actualización de software. Si persiste, diagnóstico de transmisión en taller especializado | Significado del código: sin verificar. La extensión de garantía de la CVT es fuente oficial **[F20: 10176204]** |

**Notas:** los códigos P17xx de Nissan son del fabricante. El ELM327 genérico puede leerlos si la computadora del motor los reporta, pero el diagnóstico completo de la CVT necesita un escáner con acceso al módulo de transmisión.

## Maxima (2016, 3.5 L V6, CVT)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0776 (solenoide de control de presión B), solo o con P0744 (convertidor de par), y la caja patina | Fluido bajo o equivocado · cuerpo de válvulas · fuga interna en el circuito de las poleas · conector o arnés · TCM sin programar | Leer todos los códigos del TCM y comparar la presión pedida con la real, en frío y en caliente, antes de cambiar piezas (🏪) | Sin verificar |
| Vibración con P17F0 o P17F1, **sin ningún otro código** | Cuerpo de válvulas, solo o con poleas y cadena | Boletín 10211993 (ver abajo) | Fuente oficial **[F20: 10211993]** |

**Si patina en marcha, no lo manejes:** puede quedarse sin avance. Trasládalo en grúa.

**Si ya cambiaron piezas de la CVT y sigue igual,** no propongas otra pieza. Pide al taller, en este orden:

1. Todos los códigos del TCM, sin borrar.
2. Nivel, estado y tipo del fluido (NS-3).
3. Comprobante de la programación. Al cambiar el cuerpo de válvulas, Nissan pide escribir sus datos de calibración en el TCM y hacer el aprendizaje del embrague **[F20: 10211993]**.
4. Conector, arnés y tierras de la caja.
5. Presión medida con manómetro y con escáner. Si las dos caen y el TCM pide más, la pérdida es real (fuga interna, bomba o válvula). Si el manómetro marca bien y el escáner no, es el sensor, su cableado o el TCM.
6. Si se confirma una fuga: sellos y anillos, y también la carcasa y la tapa donde sellan. Revisar además el enfriador, que puede devolver limadura a la caja reparada.

## NP300 y Frontier 4 cilindros (D23, aprox. 2015 en adelante)

En otros países se llama **Navara**. No se vende en EE. UU. y la Frontier V6 es otra camioneta: no le apliques sus boletines ni llamados. Pregunta el motor (2.5 gasolina o diésel) antes de diagnosticar.

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| El motor se apaga andando, sin códigos o de forma intermitente (2016–2018, con llave mecánica) | Switch de encendido: la llave se puede mover de la posición ON con la vibración | Con el auto detenido y en neutral, mover suavemente la llave y el llavero: si el tablero parpadea o el motor se corta, es el switch. Antes de comprarlo, preguntar en la agencia, con el VIN, si esta camioneta entra en el llamado: no todas entran | Fuente oficial **[F29: REC-001113]**; en México, **[F28: alerta 26/2020]** |
| P0011 o P0016 con ruido de cadena al arrancar en frío (2.5 gasolina) | Aceite bajo o sucio; después, solenoide del VVT; al final, cadena estirada o tensor | Nivel y estado del aceite primero. Si el ruido sigue con aceite correcto, comparar las señales de cigüeñal y árbol de levas con osciloscopio (🏪) antes de abrir el motor | Sin verificar |

**Llamados a revisión fuera de EE. UU.:**

| Referencia | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| **[F28: alerta 26/2020]** (México) | NP300 2017 y 2018, Frontier 2017; también March, Versa y Tiida 2017 y 2018, y Urvan 2017 | El switch de la llave mecánica se desgasta y la llave se puede mover de ON | El motor se apaga andando. Si el VIN está incluido, la revisión y el cambio son sin costo; no tiene fecha de cierre |
| **[F29: REC-001113]** (Australia) | Navara 2016–2017 | Resorte interno del switch de encendido con defecto | El motor se apaga andando y, en un choque, las bolsas de aire pueden no activarse |
| **[F29: REC-001101]** (Australia) | Navara D23 2.5 gasolina, 2014–2016 | La computadora no enciende la luz si la sonda O2 trasera hace corto. Se corrige reprogramándola | Nada: puede haber falla de la sonda trasera con la luz apagada |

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

### CVT: P0776, P17F0 y P17F1

Cada boletín vale solo para sus modelos y sus códigos: si hay un código que no está en su lista, no aplica.

| Boletín | Autos | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10211993 (NTB17-039) | Con V6: Maxima 2016–2021, Altima 2013–2018, Pathfinder 2013–2020, Murano 2015–2021, Quest 2015–2017 | Vibración con P17F0: cambiar el conjunto de poleas y cadena, y el cuerpo de válvulas. Con P17F1: revisar la cadena; si está bien, solo el cuerpo de válvulas; si no, las dos cosas | Con P0776, P0744 u otro código guardado, este boletín **no aplica** |
| 10167389 (NTB18-077) | Sentra Turbo y Rogue Sport 2017–2018 | P0776: revisar la banda de la CVT. Si patinó, se cambia la CVT completa; si está bien, el cuerpo de válvulas | No aplica si también hay P0744, P0746, P0841, P0965, P2813 o P17F0 |
| 10232664 (NTB22-021) | Kicks 2018–2022, Versa 2020–2022 | Procedimiento para P0746, P0776, P0841, P0965, P17F0 y P17F1, entre otros | Hay que leer el TCM para saber qué rama sigue |

## Llamados de Profeco (México)

Alertas oficiales **[F28]**, consultadas el 30 de diciembre de 2026 (ver [fuentes](../referencias/fuentes.md)). La reparación es sin costo **solo si el VIN está incluido**: dilo como posibilidad y pide confirmarlo en la agencia.

| Alerta | Modelo y años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 26/2020 | Versa, March, Tiida y NP300 2017 y 2018; Frontier y Urvan 2017 | Switch de encendido: la llave se puede mover de ON con la vibración | El motor se apaga andando; puede pasar en baches y volver a prender |
| 10/2020 | Versa 2020 (58 autos) | Orificio en la costura del tanque de combustible | 🔴 Olor fuerte a gasolina en la parte trasera, o fuga |
| 63/2021 | Sentra 2020 manual | Conjunto de control de la transmisión manual fuera de especificación | No entra la velocidad que se elige |
| Comunicado del 6 de noviembre de 2026 | X-Trail e-Power 2023 en adelante (11 148 autos) | El controlador de la batería de iones de litio detecta una falla que no existe | 🔴 Pierde potencia de golpe y puede detenerse. Es híbrida: ver [híbridos y eléctricos](../referencias/hibridos-electricos.md) |

**Bolsas de aire Takata [F28: alerta 32/2020]:** incluye Sentra 2006, Tiida 2007–2018 y NP300 2011–2015.
