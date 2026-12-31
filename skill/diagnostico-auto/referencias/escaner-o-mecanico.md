# ¿Se resuelve con el escáner o va al mecánico?

Las citas **[F…]** están en [fuentes.md](fuentes.md).

## Lo que el escáner puede y no puede ver

El OBD2 nació para controlar emisiones. Vigila el catalizador, las sondas O2, la EGR, el sistema de combustible, los fallos de encendido, el EVAP y la computadora con sus sensores y actuadores **[F1]**; en palabras del CARB, "prácticamente todo componente que pueda afectar las emisiones" **[F2]**. Eso deja fuera dos cosas que conviene decir siempre:

- **Lo que no tiene que ver con emisiones no genera códigos de motor**: frenos, suspensión, dirección, la mayoría de los ruidos, fugas de líquidos, carrocería. "Sin códigos" no significa "sin falla" **[F1]**.
- **El escáner ve el síntoma, no siempre la causa.** Un P0302 dice que el cilindro 2 falla, pero no si es la bujía, el inyector o una válvula que no sella. Las causas mecánicas se confirman con pruebas físicas (compresión, vacío) que hace un mecánico **[F3]**.

Además, un ELM327 genérico está hecho para la computadora del motor. El conector intenta leer otros módulos con `escanear_modulos` (ABS, airbag, transmisión, carrocería), con estos límites:

- **Autos CAN (aprox. 2008 en adelante):** aparecen los módulos que usan el método estándar. Los que usan uno propio de la marca, o están detrás de una pasarela que bloquea, no aparecen.
- **GM anterior a CAN con J1850 VPW:** motor, ABS, carrocería y airbag.
- **Los demás autos anteriores a CAN (ISO 9141-2, KWP, J1850 PWM):** no se puede; hace falta un escáner de la marca o multimarca.
- **Adaptadores clon que rechazan `ATSH`:** `escanear_modulos` lee solo el motor y lo avisa. Para ABS, airbag, transmisión y carrocería hace falta otro adaptador o un escáner multimarca.

Un módulo que no aparece, o que sale con `codigos` en null, **no está comprobado**: dilo así, nunca "el ABS está bien". Con la luz de ABS o de airbag encendida, si el módulo no aparece, va a un escáner con acceso (🏪).

## Los tres veredictos

| Veredicto | Cuándo | Ejemplos |
|---|---|---|
| **💻 Se resuelve con el escáner** | El problema está en los datos o en la electrónica, y leer, interpretar y seguir un procedimiento basta para cerrarlo. | Código guardado de una falla ya reparada; monitores incompletos después de borrar; datos tomados en frío que parecían falla; voltaje bajo de batería que generó códigos falsos; un reaprendizaje que se hace con un procedimiento (por ejemplo, el de ralentí en Nissan). |
| **🔧 Lo resuelves tú, con el escáner como guía** | El escáner ubicó la zona, y la prueba o la reparación es sencilla, con herramientas básicas. | Manguera de vacío rota, tapa del tanque floja, bujía o bobina (prueba de intercambio), limpieza del MAF o del cuerpo de aceleración, batería o bornes. |
| **🏪 Va al mecánico** | La causa probable es mecánica, o la siguiente prueba necesita equipo, experiencia o seguridad. | Compresión baja, distribución (cadena o banda), juntas, transmisión interna, presión de combustible, inyectores, frenos, dirección, airbag, fugas de combustible. |

La IA guía el diagnóstico, pero no puede ver, oír ni medir piezas. Tampoco reprograma la computadora: las actualizaciones de software las hace la agencia o un taller con equipo de fábrica.

## Señales de que la falla es mecánica

- **Las pruebas eléctricas salen bien y la falla sigue.** Si el fallo de un cilindro no se muda al intercambiar la bobina, la bujía y el inyector, lo que queda es mecánico: compresión o válvulas. Conviene descartar lo mecánico temprano, antes de seguir cambiando piezas de encendido o combustible **[F3]**.
- **Valores de referencia que el mecánico va a medir:** vacío de 18–22 inHg en ralentí y compresión mínima de unos 120 psi al dar marcha **[F3]**. Un vacío que pulsa indica un cilindro que no sella, típicamente una válvula **[F3]**.
- **Códigos de correlación entre cigüeñal y árbol de levas** (P0016 a P0019): suelen apuntar a la distribución (cadena estirada, banda corrida o tensor), aunque a veces es el sensor o la válvula del VVT (conocimiento general de taller).
- **Señales que se ven, se oyen o se huelen:** humo azul (quema aceite), humo blanco con olor dulce (quema anticongelante), ruido metálico o golpeteo del motor, pérdida de aceite o anticongelante sin fuga visible, olor a combustible (conocimiento general de taller).
- **Síntomas de sistemas que el OBD2 no vigila:** frenos, dirección, suspensión, vibraciones al frenar o en curvas **[F1]**.

## Cuando va al mecánico: el resumen para el taller

Mandar al mecánico no es abandonar al usuario. Ofrécele un resumen corto, y escríbelo si lo acepta, que pueda mostrar en el taller, para que no le cobren por diagnosticar desde cero:

> **Para el mecánico:** Tsuru 2015 · P0302 con luz parpadeante · intercambio de bobina y bujía con el cilindro 3: el fallo **no** se mudó · Siguiente prueba sugerida: compresión del cilindro 2.

Incluye: auto, códigos, datos clave, pruebas ya hechas con su resultado y la siguiente prueba sugerida.
