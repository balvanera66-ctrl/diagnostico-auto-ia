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
| [Vacío del motor](#vacío-del-motor) | Ver si los cilindros sellan bien, sin desarmar | 🔧 / 🏪 |
| [Compresión](#compresión) | Confirmar una causa mecánica (anillos, válvulas, junta) | 🏪 |
| [Presión de combustible](#presión-de-combustible) | Bomba, filtro, regulador o inyectores | 🏪 |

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

**Para qué:** encontrar el aire que entra sin pasar por el sensor y empobrece la mezcla (P0171/P0174, ajustes altos en ralentí que bajan a 2500 rpm).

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
