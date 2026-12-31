# Suzuki

Fallas típicas reportadas en talleres. Salvo las marcadas como **Confirmado**, están **sin verificar** con casos del proyecto: úsalas para ordenar sospechas y confírmalas con pruebas.

Suzuki dejó de vender autos en EE. UU. en 2012, así que casi no hay llamados a revisión ni quejas de la NHTSA para sus modelos recientes.

## Swift (2008, 1.3 L gasolina)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0130 con ajuste largo muy positivo (+13 % o más) y ralentí alto | Fuga de vacío; en el caso, el servofreno. **No es la sonda** | Si los ajustes bajan al acelerar, es fuga de vacío. Tapar la manguera del servofreno: si los ajustes vuelven a cero, es el servofreno. Otra prueba: con la manguera puesta, pisar el freno; si el ajuste corto se dispara, el servofreno fuga | Confirmado: [caso](../../../casos/suzuki-swift-2008-p0130.md) (confirmado al tapar la manguera; el video no muestra el cambio) |

**Notas del modelo:** según el autor del caso, estos Suzuki ponen un código de la sonda O2 (P0130) cuando la mezcla está pobre, en lugar de P0171. Antes de cambiar la sonda, revisa los ajustes de combustible. Tiene un sensor de relación aire-combustible (banda ancha) antes del catalizador: en el escáner se lee en miliamperes, con positivo = pobre y negativo = rico.

## Swift diésel (con filtro de partículas)

| Código o síntoma | Causa típica | Cómo confirmarla | Estado |
|---|---|---|---|
| P0697 (referencia de voltaje C) que vuelve al borrarlo, luz de control de tracción encendida | Sensor de presión diferencial del filtro de partículas (DPF) en corto, que jala la referencia de 5 V | Desconectar el sensor del DPF: si el código de referencia se va, es el sensor. Con multímetro: la alimentación baja de 5 V a unos 3.5 V al conectarlo | Confirmado: [caso](../../../casos/suzuki-swift-diesel-p0697.md) |

**Notas del modelo:** varios sensores comparten esa referencia de 5 V, así que una falla en uno puede traer códigos de otros módulos, como el de control de tracción.

## Llamados de Profeco (México)

Alertas oficiales **[F28]**, consultadas el 30 de diciembre de 2026 (ver [fuentes](../referencias/fuentes.md)). La reparación es sin costo **solo si el VIN está incluido**: dilo como posibilidad y pide confirmarlo en la agencia.

| Alerta | Modelo y años | Qué falla | Qué notaría el dueño |
|---|---|---|---|
| 38/2023 | Swift 2018–2022, Swift Sport 2019–2022, S-Cross 2017–2023, entre otros | Válvula de la bomba de vacío, que se dilata con el etanol de la gasolina | Menor asistencia del freno. Profeco la describe como leve; si el pedal se pone duro, 🔴 |
