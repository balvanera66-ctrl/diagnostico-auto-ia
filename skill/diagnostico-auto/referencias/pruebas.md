# Pruebas paso a paso

Cómo hacer las pruebas que recomienda la skill. Las citas **[F…]** están en [fuentes.md](fuentes.md); lo que no tiene cita es conocimiento general de taller. Los valores exactos dependen del motor: cuando haya un dato de fábrica, ese manda.

Cada prueba dice quién la puede hacer: **🔧 Tú** (el dueño, con herramientas básicas) o **🏪 Taller** (necesita equipo, experiencia o es riesgosa). Al explicar una prueba al usuario, da solo la que toca ahora, no la lista entera.

| Prueba | Para qué | Quién |
|---|---|---|
| [Intercambio de bobina, bujía o inyector](#intercambio-de-bobina-bujía-o-inyector) | Saber si un fallo de cilindro es de una pieza o mecánico | 🔧 |
| [Batería y alternador](#batería-y-alternador) | Descartar voltaje bajo, que causa códigos falsos y fallas raras | 🔧 |
| [Fugas de vacío](#fugas-de-vacío) | Encontrar el aire falso que causa mezcla pobre (P0171/P0174) | 🔧 / 🏪 |
| [Limpieza del MAF](#limpieza-del-maf) | Mezcla pobre o P0101 por un MAF sucio | 🔧 |
| [Limpieza del cuerpo de aceleración](#limpieza-del-cuerpo-de-aceleración) | Ralentí bajo o inestable | 🔧 |
| [Sensores de temperatura en frío](#sensores-de-temperatura-en-frío) | Descubrir un sensor que miente | 🔧 |
| [Sensores con multímetro](#sensores-con-multímetro) | Saber si un sensor, su cableado o su conector tiene la culpa de un código de circuito | 🔧 / 🏪 |
| [Vacío del motor](#vacío-del-motor) | Ver si los cilindros sellan bien, sin desarmar | 🔧 / 🏪 |
| [Compresión](#compresión) | Confirmar una causa mecánica (anillos, válvulas, junta) | 🏪 |
| [Presión de combustible](#presión-de-combustible) | Bomba, filtro, regulador o inyectores | 🏪 |

**¿Híbrido o eléctrico?** Lee antes [híbridos y eléctricos](hibridos-electricos.md): hay alto voltaje, el motor puede arrancar solo y varias de estas pruebas no se hacen igual.

Las pruebas de sonda O2, catalizador y ralentí con el escáner están en [datos-en-vivo](datos-en-vivo.md) (sección "Grabaciones").

## Intercambio de bobina, bujía o inyector

**Para qué:** un código P0301–P0308 dice qué cilindro falla, pero no por qué. Mover la pieza sospechosa a otro cilindro muestra si el fallo la sigue.
**Necesitas:** el escáner y herramientas básicas (llave de bujías).

1. Anota el código (por ejemplo, P0302) y borra los códigos.
2. Con el motor **frío y apagado**, cambia la bobina (o el cable) del cilindro que falla con la de un cilindro vecino.
3. Arranca, deja el motor en ralentí unos minutos y maneja un poco. Vuelve a leer los códigos (o el modo 06, si el auto lo reporta).
4. **Si el código se muda** (P0302 pasa a P0303): era la bobina o el cable.
5. **Si no se muda:** repite con la bujía. Si tampoco se muda, en el taller pueden intercambiar el inyector.
6. **Si el fallo no sigue a ninguna pieza**, la causa es mecánica (compresión o válvulas). Va al taller **[F3]**.

**Cuidado:** desconecta y conecta las bobinas con el motor apagado. Al sacar la bujía, mírala: negra y seca (mezcla rica), mojada de gasolina (no hay chispa) o con aceite (el aceite entra a la cámara) también son pistas.

## Batería y alternador

**Para qué:** un voltaje bajo genera códigos falsos (sobre todo U y P06xx) y fallas eléctricas raras. Es la prueba más barata, y conviene hacerla primero.
**Necesitas:** un multímetro o el escáner (el dato `CONTROL_MODULE_VOLTAGE` o el voltaje que muestra `estado_conexion`).

1. **Batería en reposo:** mide con el motor apagado después de **al menos 4 horas** sin usar el auto (lo ideal es de un día para otro) **[F10]**:

   | Voltaje | Carga aproximada |
   |---|---|
   | 12.65 V | 100 % |
   | 12.45 V | 75 % |
   | 12.24 V | 50 % |
   | 12.06 V | 25 % |

2. **Alternador:** con el motor en marcha deben verse **13.5–14.7 V**. Menos de 13 V: el alternador no carga (o la banda patina). Más de 15 V: falla el regulador.
3. **Bornes:** revisa que no estén flojos ni con sulfato (polvo blanco o verde). Un borne flojo da los mismos síntomas que una batería mala.

**Cómo leerlo:** una batería puede marcar buen voltaje y aun así no tener fuerza para arrancar (por edad o daño interno). El voltaje no lo muestra; para eso está la prueba de carga que hacen en una tienda de baterías o en el taller **[F10]**.

## Fugas de vacío

**Para qué:** encontrar el aire que entra sin pasar por el sensor y empobrece la mezcla (P0171/P0174, ajustes altos en ralentí que vuelven a lo normal a 2500 rpm).

**1. Revisión a la vista (🔧):** con el motor en ralentí, escucha si hay un siseo. Revisa las mangueras alrededor del múltiple de admisión, la del servofreno y las de la PCV (ventilación del cárter). Busca grietas, mangueras resecas o sueltas.

**2. Spray de limpiador (🔧):** con el motor en ralentí y el escáner mostrando el ajuste corto (STFT), rocía **poco** limpiador de carburador sobre una unión a la vez. Si las rpm cambian o el ajuste corto baja de golpe, ahí está la fuga.
**Cuidado:** el spray es **inflamable**. Nunca lo rocíes sobre el escape, el múltiple de escape u otras partes calientes, aléjate de cables de bujía con chispas y ten un extintor a mano **[F13]**.

**3. Prueba de humo (🏪):** un equipo llena la admisión de humo y el humo sale por la fuga. Es la forma más segura y la que ubica la fuga exacta **[F12]**. Si el spray no encontró nada, este es el siguiente paso.

## Limpieza del MAF

**Para qué:** un MAF sucio mide menos aire del real; la mezcla queda pobre (P0171, P0101).
**Necesitas:** limpiador **específico para MAF** (no limpiador de carburador ni de frenos, que dañan el sensor).

1. Con el motor apagado, desconecta el conector y saca el sensor.
2. Rocía el limpiador sobre los hilos o la placa del sensor, **sin tocarlos** con nada.
3. Deja secar por completo (unos 10 minutos) antes de volver a instalarlo.
4. Revisa que el ducto entre el MAF y el cuerpo de aceleración no esté roto ni suelto: el aire que entra por ahí no se mide.
5. Borra los códigos y maneja un rato. El dato del MAF puede no cambiar recién limpio: sube cuando la computadora vuelve a aprender.

## Limpieza del cuerpo de aceleración

**Para qué:** el carbón alrededor de la mariposa cambia el aire en ralentí: ralentí bajo, inestable o que se apaga (P0505–P0507).

1. Con el motor apagado, quita el ducto de aire y limpia la mariposa y sus bordes con limpiador de cuerpo de aceleración y un trapo.
2. En cuerpos de aceleración electrónicos, **no fuerces la mariposa con la mano** con la llave en ON.
3. Después, algunas marcas necesitan un **aprendizaje de ralentí** (💻) para que el ralentí vuelva a lo normal; por ejemplo, Nissan (ver [marcas/nissan](../marcas/nissan.md)).

## Sensores de temperatura en frío

**Para qué:** un sensor de temperatura del motor que miente hace que la computadora calcule mal la mezcla (mezcla rica, arranque difícil, consumo alto).

1. Deja el auto parado toda la noche.
2. Antes de arrancar, con la llave en ON, compara en el escáner `COOLANT_TEMP`, `INTAKE_TEMP` y `AMBIANT_AIR_TEMP`.
3. Deben estar casi iguales (±5 °C). Si uno está muy distinto, ese sensor está mal o su cableado tiene un problema.

## Sensores con multímetro

**Para qué:** ante un código de circuito "bajo", "alto" o "sin señal", saber si falla el sensor o lo que le llega. Primero compara el dato en vivo con la realidad (temperatura, posición del pedal); después mide en el conector.
**Necesitas:** multímetro digital y, de preferencia, el diagrama del auto. Mide por detrás del conector, sin perforar los cables.

**Regla de los tres cables:** casi todos los sensores de la computadora tienen una **referencia de 5 V**, una **tierra** y una **señal**. Con la llave en ON y el sensor conectado:
- **No hay 5 V en la referencia:** cable cortado o un sensor en corto que tumba la referencia de todos (P0641/P0651). No es el sensor que estás midiendo.
- **Hay 5 V, pero en el cable de tierra aparece casi el mismo voltaje:** falta la tierra de sensores, que sale de la computadora y no del chasis. Las señales se van arriba. No es el sensor: revisa el cable y, si está bien, sigue [¿es la computadora?](#es-la-computadora)
- **Hay 5 V, la tierra está bien y la señal no se mueve:** es el sensor.
- **La señal aparece y desaparece al mover el arnés:** es el conector o el cable.

| Sensor | Qué medir | Valor normal (aproximado) | Quién |
|---|---|---|---|
| Temperatura del motor (ECT) y del aire (IAT, MAT) | Resistencia del sensor desconectado, o la señal conectado | En frío (unos 20 °C): 2–3 kΩ. Caliente (unos 85 °C): 200–400 Ω. Baja de forma pareja al calentar. Con un secador de pelo en la punta del IAT, la resistencia debe bajar sin saltos **[F21]** | 🔧 |
| Acelerador (TPS) | Señal al abrir despacio la mariposa, llave en ON, motor apagado | Cerrado: 0.4–1 V. Abierto a fondo: 4–4.7 V. Sube parejo, sin caídas ni saltos | 🔧 |
| Pedal del acelerador (APP) | Las dos señales del pedal | Las dos suben parejas al pisar; una suele ser la mitad de la otra o ir al revés, según la marca | 🏪 |
| Presión del múltiple (MAP) | Señal con la llave en ON y en ralentí | Llave en ON: 4–4.8 V a nivel del mar (menos en altura). Ralentí: 1–1.5 V. Con una bomba de vacío manual, el voltaje baja al subir el vacío | 🔧 |
| Caudal de aire (MAF) | Mejor con el escáner (g/s) | Ver [datos en vivo](datos-en-vivo.md): unos 1 g/s por litro de cilindrada en ralentí, y sube al acelerar | 🔧 |
| Sonda O2 delantera (de zirconio) | Señal con el motor caliente, a 2500 rpm | Oscila entre 0.1 y 0.9 V varias veces por segundo. Las de banda ancha (A/F) no se miden así: usa el escáner | 🔧 |
| Cigüeñal y árbol de levas, inductivo (2 cables) | Resistencia y voltaje alterno al dar marcha | Resistencia de unos cientos a 1500 Ω según el sensor; al dar marcha, voltaje alterno que sube con las rpm | 🏪 |
| Cigüeñal y árbol de levas, de efecto Hall (3 cables) | Referencia, tierra y señal | Referencia de 5 o 12 V. Al girar el motor a mano despacio, la señal salta entre 0 V y la referencia. Fuera del motor, pasarle un metal o un imán por la punta cambia la señal **[F21]** | 🏪 |
| Detonación (KS) | Conector, tierra del sensor y par de apriete | Casi todos son piezoeléctricos: no se prueban por resistencia. Revisar el conector, que no haya continuidad del cable al cuerpo del motor y que esté apretado al par de fábrica. Para ver la señal hace falta un osciloscopio | 🏪 |
| Presión de aceite (OPS) | Manómetro mecánico en el lugar del sensor | Depende del motor; regla de taller: unos 10 psi por cada 1000 rpm con el motor caliente. Si el manómetro marca bien y el foco se enciende, es el sensor **[F21]** | 🏪 |
| Velocidad de rueda (ABS) y del vehículo (VSS) | Comparar las velocidades de las ruedas en el escáner | Todas iguales al ir derecho. Si uno marca 0 o salta, revisar ese sensor, su cable y el anillo dentado. Los inductivos miden de unos cientos a 2000 Ω | 🔧 / 🏪 |
| Presión del tanque (FTP) | Señal con la tapa del tanque abierta | Con la tapa abierta, el escáner debe marcar 0 de presión (unos 2.5 V en muchos modelos) | 🔧 |

Los valores exactos cambian por marca y motor; si hay un dato de fábrica, ese manda. En internet circulan tablas con valores equivocados (por ejemplo, 50 Ω para el sensor de temperatura a 80 °C): si una medición no cuadra, compárala con otro auto igual o con el manual.

## ¿Es la computadora?

**Para qué:** no comprar una computadora sin necesidad, y tampoco seguir cambiando sensores cuando la culpable sí es ella. Se llega por descarte: un experto de la revista MOTOR calcula que solo alrededor del 40 % de los cambios de computadora hacen falta **[F22]**.
**Quién:** 🏪. Hace falta el diagrama del auto y un multímetro. Costo si es la causa: **$$$**.

**Sospecha de ella cuando:**
- Fallan a la vez varias cosas que solo comparten la computadora: sin chispa y sin pulso de inyectores, o dos sensores con señal alta al mismo tiempo.
- En el conector de la pieza falta algo que debe dar la computadora (5 V, tierra de sensores o el mando de un actuador) y el cable hasta ella está bien.
- El escáner lee los códigos pero no deja borrarlos. Sola es una pista débil: también pasa con el motor encendido o si la falla sigue presente. Pesa más si, además, no da chispa ni inyección.

Un código como P0606 ("falla del procesador") no basta: a veces lo provoca otra pieza **[F22]**.

**Antes de culparla, en este orden:**
1. **Batería y fusibles.** Una batería mala provoca muchos códigos falsos **[F22]**.
2. **Conector de la computadora:** bien encajado, sin óxido, agua ni pines doblados ([caso](../../../casos/ford-transit-u0100.md): estaba a medio enchufar).
3. **Todas sus tierras, con corriente pasando.** Multímetro entre el borne negativo de la batería y cada pin de tierra, con el conector enchufado. Con la llave en ON: hasta 0.1 V está bien; más de 0.3 V es una tierra mala **[F23]**. Dando marcha, más de 0.2 V es sospechoso, aunque algunos autos sanos llegan al doble **[F22]**. Medir resistencia no sirve para esto **[F22]** **[F23]**.
4. **Todas sus alimentaciones,** igual: entre el positivo de la batería y cada pin, con el mismo límite al dar marcha **[F22]**.
5. **Que reciba lo que necesita para trabajar:** rpm al dar marcha (sensor del cigüeñal) e inmovilizador. Sin eso no da chispa ni inyección aunque esté sana **[F22]**.
6. **El cable entre la computadora y la pieza:** continuidad, y que no toque tierra ni positivo.
7. **Que la orden no salga.** Ver con una lámpara de prueba para inyectores (*noid*) o un osciloscopio si la computadora manda la señal. Si la manda, la falla está en la pieza o en el cable. Si no la manda, mide la pieza antes de culparla: puede cortar la orden para protegerse de un inyector o solenoide en corto **[F22]**.
8. **Si el código es de un solenoide o una bobina,** intercambia en el conector los cables de dos iguales: si el código cambia al otro circuito, la falla sigue a la pieza y no es la computadora. En un [caso](../../../casos/dodge-ram-1500-2006-p0750.md) la resistencia medía normal y aun así era el solenoide.

**Cómo leerlo:** si todo lo anterior está bien y la computadora sigue sin dar la tierra, los 5 V o el mando, la falla está dentro de ella. Si falta alguna prueba, dilo como sospecha y pide la prueba que falta.

**Si es ella:**
- **Busca qué la dañó antes de poner otra.** Un solenoide, inyector o bobina en corto puede quemar también la nueva **[F24]**.
- **No siempre hay que cambiarla.** Un taller de electrónica puede repararla o desbloquearla: en un [Seat Ibiza](../../../casos/seat-ibiza-2007-pedal-acelerador.md) se soldó una pista y en un [Renault Logan](../../../casos/renault-logan-no-arranca.md) se desbloqueó y reprogramó.
- **Una usada o nueva rara vez funciona con solo enchufarla:** muchas hay que programarlas, sobre todo si el auto tiene inmovilizador, y algunas no se pueden pasar de un auto a otro **[F22]**. Pregunta ese costo antes de comprarla.

## Vacío del motor

**Para qué:** ver si los cilindros sellan bien, sin desarmar nada.
**Necesitas:** un vacuómetro conectado a una toma de vacío del múltiple de admisión.

- **Normal:** de **18 a 22 inHg** en ralentí, con la aguja estable **[F3]**.
- **La aguja pulsa** de forma regular: un cilindro no sella, típicamente una válvula **[F3]**. Sigue la prueba de compresión.
- **Bajo y estable:** fuga de vacío grande o distribución atrasada.

En altura el vacío es menor: resta aproximadamente 1 inHg por cada 300 m sobre el nivel del mar (conocimiento general de taller).

## Compresión

**Para qué:** confirmar una causa mecánica cuando un fallo de cilindro no sigue a ninguna pieza **[F3]**.
**Quién:** 🏪 (se hace en el taller, o tú si tienes el manómetro de compresión y experiencia).

1. Motor a temperatura de trabajo, bujías fuera y la inyección y el encendido desactivados (fusible o relé de la bomba y de las bobinas), para que no salga combustible ni chispa.
2. Acelerador a fondo y dar marcha 4 o 5 vueltas por cilindro; anotar la lectura de cada uno.
3. **Cómo leerlo:**
   - Lo normal depende del motor (dato de fábrica); como referencia, unos **120 psi o más** **[F3]**.
   - La diferencia entre el cilindro más alto y el más bajo debe ser **menor al 10 %** **[F11]**.
4. **Prueba húmeda** en el cilindro bajo: echar **una cucharadita** de aceite de motor y medir de nuevo **[F11]**:
   - **Sube:** el aceite selló los anillos; están gastados.
   - **No cambia:** la fuga está en las válvulas.
   - **Dos cilindros vecinos bajos:** sospecha de la junta de cabeza.

## Presión de combustible

**Para qué:** confirmar si llega suficiente combustible (mezcla pobre en todo el rango, se apaga, tarda en arrancar).
**Quién:** 🏪. Trabajar con gasolina a presión es peligroso.

1. Conectar el manómetro a la toma del riel de inyectores.
2. **Llave en ON, motor apagado:** la presión debe subir rápido y mantenerse en el valor de fábrica **[F14]**.
3. **Motor en marcha:** comparar en ralentí y acelerando con el dato de fábrica.
4. **Apagar y esperar:** el sistema debe sostener la presión varios minutos **[F14]**.
   - **Si cae rápido:** fuga por la válvula de retención de la bomba, el regulador o un inyector **[F14]**. Coincide con autos que tardan en arrancar después de estar parados.
5. **Cuidado:** aliviar la presión antes de desconectar el manómetro, nunca conectarlo ni quitarlo con la llave en ON, y trabajar lejos de chispas y llamas.

Algunos modelos tienen llamados a revisión por la bomba de combustible: revisa los archivos de [marcas/](../marcas/) antes de pagar una bomba nueva.
