# Nissan

Fallas típicas reportadas en talleres. Todas están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

## Generales de la marca

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Ralentí alto o inestable después de limpiar el cuerpo de aceleración o desconectar la batería | Falta el **aprendizaje de ralentí** (Idle Air Volume Learning) | Hacer el procedimiento de aprendizaje del manual de servicio, con el motor caliente; si el ralentí se normaliza, era eso | Sin verificar |
| P0011 (sincronización de válvulas, banco 1) | Aceite bajo, sucio o de viscosidad incorrecta; después, la válvula solenoide del VVT | Revisar nivel y estado del aceite antes de cualquier pieza; cambiar aceite y volver a leer | Sin verificar |

## Versa, March y Sentra con transmisión CVT (aprox. 2012 en adelante)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P17F0 / P17F1 (códigos de Nissan para la CVT), vibración o patinamiento al arrancar | Fluido CVT degradado o bajo, desgaste interno de la CVT o software desactualizado | Revisar nivel y estado del fluido (solo el fluido CVT original especificado); consultar en la agencia si hay actualización de software. Si persiste, diagnóstico de transmisión en taller especializado | Sin verificar |

**Notas:** los códigos P17xx de Nissan son del fabricante. El ELM327 genérico puede leerlos si la computadora del motor los reporta, pero el diagnóstico completo de la CVT necesita un escáner con acceso al módulo de transmisión.

## Tsuru (motor 1.6 L)

**Antes de escanear:** confirma que el auto tenga el **conector OBD2 de 16 pines**. Algunas versiones usan el conector propio de Nissan, y un ELM327 no puede leerlas.

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| Se apaga en caliente y no arranca hasta enfriarse (versiones con distribuidor) | Sensor de posición dentro del distribuidor | Ver si el tacómetro marca rpm al dar marcha cuando falla; si marca 0, el sensor no envía señal | Sin verificar |
