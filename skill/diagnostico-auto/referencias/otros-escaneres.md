# Datos de otros escáneres

Cada escáner nombra distinto los mismos datos. Equivalencias comunes:

| Dato | Otros nombres |
|---|---|
| Ajuste corto de combustible | STFT, ST FT B1, Short Term Fuel Trim, Ajuste corto plazo, SHRTFT1 |
| Ajuste largo de combustible | LTFT, LT FT B1, Long Term Fuel Trim, Ajuste largo plazo, LONGFT1 |
| Sonda O2 banco 1 sensor 1 | O2S11, O2 B1S1, HO2S11, Sensor O2 B1 S1 |
| Estado del sistema de combustible | Fuel System Status, FUELSYS1, OL / CL (Open / Closed Loop) |
| Temperatura del motor | ECT, Coolant Temp, Temp. refrigerante |
| Presión del múltiple | MAP, Intake Manifold Pressure |
| Caudal de aire | MAF, Mass Air Flow |

**Unidades:** convierte antes de comparar con las tablas. °F → °C: (°F − 32) × 5/9 (195 °F ≈ 90 °C). inHg → kPa: × 3.39. psi → kPa: × 6.9. lb/min → g/s: × 7.56. Si la sonda aparece como **lambda o A/F** (valores cerca de 1.0 o de 14.7) en lugar de voltios, es de banda ancha: lambda 1.0 = mezcla correcta, menor a 1 = rica, mayor a 1 = pobre.

Si una foto está borrosa o un valor no se lee, pide que lo confirme en lugar de adivinar.

## Si el escáner no conecta

Ve en orden; casi siempre es uno de los primeros puntos.

1. **Llave en ON** (o el motor en marcha). Con la llave apagada, muchas computadoras no responden.
2. **¿Enciende la luz del adaptador?** El pin 16 del conector lleva +12 V de la batería y los pines 4 y 5 son tierra **[F21]**. Si el adaptador no enciende, revisa el fusible del encendedor o de accesorios, que en muchos autos es el mismo. Con un multímetro, entre el pin 16 y el 4 debe haber unos 12 V.
3. **¿El auto tiene OBD2?** En Estados Unidos lo tienen todos los autos a gasolina desde 1996; en Europa (EOBD), desde 2001 en gasolina. Los más viejos, o algunas versiones con conector propio de la marca, no los lee un ELM327 (ver [marcas/nissan](../marcas/nissan.md)).
4. **Protocolo.** Desde 2008 casi todos usan CAN, por los pines 6 y 14. Los anteriores pueden usar los pines 7 (ISO 9141 / KWP2000) o 2 y 10 (J1850 de Ford y GM) **[F21]**. Muchos ELM327 clones baratos (los que dicen "v2.1") fallan con los protocolos viejos: prueba con otro adaptador o fija el protocolo a mano en la app.
5. **La conexión con el teléfono.** El iPhone no ve los adaptadores Bluetooth clásicos: necesita uno Wi-Fi o Bluetooth LE. En los Wi-Fi, el teléfono queda conectado a la red del adaptador y pierde internet mientras tanto.
6. **Conecta, pero no ve el ABS, las bolsas de aire o la transmisión.** Es normal: un ELM327 con apps genéricas lee solo lo del motor y las emisiones. El conector de este proyecto puede leer otros módulos en algunos autos con `escanear_modulos` (ver [escáner o mecánico](escaner-o-mecanico.md)). Para el resto hace falta un escáner que entre a ellos (ver P0700 en [códigos comunes](codigos-comunes.md)).
7. **Si nada responde y hay códigos U en otro escáner,** puede ser la red del auto: ver la sección de comunicación en [códigos comunes](codigos-comunes.md#comunicación-entre-módulos-u).
