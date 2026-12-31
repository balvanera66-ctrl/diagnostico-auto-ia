# Hyundai y Kia

Las dos marcas comparten motores (por ejemplo, el 2.0 Nu MPI), así que van juntas.

Datos de la NHTSA (mercado de EE. UU.), consultados el 1 de diciembre de 2026. Los llamados se citan como **[F4: campaña]** y las quejas como **[F5]** (ver [fuentes](../referencias/fuentes.md)). Un llamado aplica solo a ciertos números de serie: el dueño lo confirma con su VIN en la agencia.

**Patrón de las marcas:** en los cuatro modelos, el **motor** es el sistema con más quejas, y la proporción de quejas que mencionan **incendio** es alta (por ejemplo, 60 de 472 en el Rio). Ante ruidos de motor, consumo de aceite o una luz de presión de aceite, tómalo en serio y revisa los llamados con el VIN **[F5]**.

## Hyundai Accent (2012–2019)

**Quejas [F5]:** 668. Motor 29 %, frenos 20 %, bolsas de aire 19 %. 49 quejas mencionan incendio. Sin llamados de motor o transmisión en este periodo.

## Hyundai Elantra (2011–2019)

**Quejas [F5]:** 4730. Motor 30 %, frenos 14 %, eléctrico 13 %, dirección 13 %. 98 quejas mencionan incendio.

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 21V301000 | 2019 (2.0 Nu MPI) | Los anillos de aceite de los pistones pueden no tener el tratamiento térmico correcto | Daño de motor (ruido, consumo de aceite), el motor se puede apagar; fuga de aceite con riesgo de incendio |

## Kia Rio (2012–2019)

**Quejas [F5]:** 472. Motor 41 %, frenos 18 %, bolsas de aire 16 %. 60 quejas mencionan incendio (13 %). Sin llamados de motor o transmisión en este periodo.

## Kia Forte (2014–2019)

**Quejas [F5]:** 1309. El motor aparece en el **47 %** de las quejas. 73 mencionan incendio.

| Campaña | Años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 21V260000 | 2017–2018 (2.0 Nu MPI) | Partículas que se pegan dentro de la bomba de aceite y la hacen fallar | Luz de presión de aceite, ruido de motor, daño de motor; se puede apagar |
| 20V750000 | 2014–2015 | Puede producirse un incendio en el compartimiento del motor | Olor a quemado o humo del cofre: detenerse de inmediato |

## Hyundai Sonata (2011, 2.4 L)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0442 / P0456 que siguen después de cambiar la tapa y las válvulas del EVAP; olor a gasolina | La brida plástica de la bomba de combustible se agrieta porque el anillo de traba metálico se oxida | Prueba de humo en el cánister; después, por la tapa bajo el asiento trasero, agua con jabón en la brida con el tanque a muy baja presión: si hay burbujas, está ahí | Confirmado: [caso](../../../casos/hyundai-sonata-2011-p0442-p0456.md) |

## Hyundai i10 (gasolina, cuerpo de aceleración con cable)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| TPS con entrada alta; el dato salta de repente a 94–100 % con la mariposa cerrada | Cable de **masa** del TPS quebrado por dentro. **No es el sensor** | Mirar el TPS en datos en vivo y mover el arnés del sensor: si salta, es el cable. Sin masa, la señal se va hacia los 5 V | Confirmado: [caso](../../../casos/hyundai-i10-tps-cable-masa.md) |
| Se acelera solo, se apaga o no arranca, con muchos códigos de circuito a la vez (cigüeñal, TPS, sonda O2) | Arnés del motor con empalmes podridos por agua y barro, y conectores sucios o flojos. **No son los sensores ni la computadora** | Con el motor en marcha, mover el arnés por tramos, sobre todo cerca del TPS y del sensor del cigüeñal: si se apaga o se acelera, ahí está. Abrir la cubierta y revisar los empalmes | Confirmado: [caso](../../../casos/hyundai-i10-se-apaga-cableado.md) |

**Notas del modelo:** los dos casos son taxis. Si alguien abrió el tornillo de tope de la mariposa para que no se apagara, hay que volver a regularlo después de reparar el cableado (en el caso, 700 a 800 rpm).

## Kia Picanto (2016 1.0 y 2018 1.2, gasolina)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Ralentí muy inestable, pierde potencia y se apaga, peor en frío y con el aire o las luces, **sin códigos** (1.0 de 2016) | Válvula de control de aceite (OCV) del variador (CVVT) de escape trabada | Comparar en datos en vivo la posición **deseada y la real** de cada árbol de levas: en el caso, la de escape estaba a unos 23° de la deseada y la de admisión bien. Después, sacar la válvula y activarla con una fuente con límite de corriente: debe moverse y hacer clic. **La resistencia no alcanza**: la trabada medía 8.2 Ω, igual que la buena | Confirmado: [caso](../../../casos/kia-picanto-2016-valvula-cvvt-escape.md) |
| Dirección dura, luz EPS encendida, C1622 en la dirección y un código del sensor de velocidad en el motor (1.2 de 2018) | Cable roto del sensor de velocidad de la rueda delantera derecha. **No es el motor ni el módulo de la dirección** | Comparar la velocidad que ven los dos módulos: en el caso, la dirección marcaba 250–255 km/h con el auto detenido y el motor 0 km/h andando. Seguir el cable del sensor desde la rueda, sobre todo si hubo un golpe de ese lado | Confirmado: [caso](../../../casos/kia-picanto-2018-c1622-direccion-dura.md) |

**Notas del modelo:**
- **Ralentí inestable después de un trabajo en la distribución:** también puede estar fuera de punto. Si las dos levas siguen a la posición deseada, el variador trabaja; si una sola queda lejos, prueba su válvula antes de desarmar la distribución.
- **El 1.2 de 2018 del caso no tiene ABS:** el velocímetro usa otro sensor, así que puede marcar bien aunque la computadora del motor y la dirección no reciban velocidad. El módulo de la dirección no se lee con un ELM327 genérico.

## Boletines del fabricante (NHTSA)

Boletines técnicos, campañas de servicio y extensiones de garantía que el fabricante envió a la NHTSA **[F20]** (ver [fuentes](../referencias/fuentes.md)). Las **extensiones de garantía son programas de EE. UU.**: en otros países pregunta en la agencia con el VIN si aplican. La información técnica (qué falla, con qué código y cómo se repara) sirve en cualquier país.

### Hyundai Elantra

| Boletín | Años | Qué indica el fabricante | Para el diagnóstico |
|---|---|---|---|
| 10227316 | 2014–2016 | Garantía del motor extendida a 15 años / 150 000 millas por daño debido al desgaste de los cojinetes de biela | Golpeteo del motor o falla de motor: preguntar por esta cobertura antes de pagar una reparación |

## Llamados de Profeco (México)

Alertas oficiales **[F28]**, consultadas el 30 de diciembre de 2026 (ver [fuentes](../referencias/fuentes.md)). La reparación es sin costo **solo si el VIN está incluido**: dilo como posibilidad y pide confirmarlo en la agencia.

| Alerta | Modelo y años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 01/2025 | Kia Rio y Rio sedán 2015–2017 | Fusible del módulo hidráulico del ABS (HECU) | 🔴 Riesgo de incendio en el motor: olor a quemado o humo |
| 05/2025 | Hyundai Elantra 2015, Veloster 2014 y 2015 (3909 autos) | Contaminación en el circuito eléctrico del ABS | 🔴 Pedal de freno raro, luz de ABS o check engine; riesgo de incendio |
| 72/2021 | Kia Forte 2017 y 2018 | Se cambian sin costo el cárter, el aceite y el filtro | Ruido anormal del motor o luces relacionadas con el motor |
| 146/2024 | Kia Forte sedán 2021–2024 (20 486 autos) | Software del tablero | La luz de ABS puede **no** encender: que esté apagada no prueba que el ABS esté bien |
