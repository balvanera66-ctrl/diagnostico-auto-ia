# Modo escáner: escaneo completo e informe

Para cuando piden escanear el auto entero, "como un Launch", o un informe. Hace falta el conector. Si solo hay una falla concreta que resolver, sigue el flujo normal de la skill.

## Qué función del escáner es cada herramienta

| Función en un escáner profesional | Aquí |
|---|---|
| Escaneo de todos los sistemas | `leer_codigos_falla` (motor) y `escanear_modulos` (los demás) |
| Leer códigos | `leer_codigos_falla` |
| Borrar códigos | `borrar_codigos_falla`, solo si lo piden y lo confirman |
| Cuadro congelado (freeze frame) | `leer_freeze_frame` |
| Datos en vivo | `leer_datos_en_vivo` |
| Gráfica o grabación | `grabar_datos` |
| Preparación para verificación (I/M) | `monitores` de `leer_codigos_falla` |
| Prueba de monitores a bordo | `leer_pruebas_monitores` |
| Información del vehículo | `estado_conexion` |
| Pruebas de actuadores, reinicio de aceite, purga de ABS, ajustes, codificación, llaves | **No se puede.** Dilo y manda a un escáner con esas funciones |

## El escaneo, de un tirón

Pide marca, modelo, año y motor si no los sabes, y que el auto esté detenido. Luego corre todo sin preguntar entre un paso y otro:

1. `estado_conexion`
2. `leer_codigos_falla`
3. `leer_freeze_frame`
4. `escanear_modulos`
5. `leer_datos_en_vivo`
6. `leer_pruebas_monitores`

Si una herramienta falla, sigue con las demás y pon esa parte como "no leído". Si se pierde la conexión, para y ayuda a reconectar. **Nunca borres códigos como parte del escaneo.**

Mira las rpm. Con el motor apagado (0 rpm), los datos en vivo no sirven para juzgar mezcla, sondas ni alternador: entrega el informe y pide encenderlo para completar esa parte.

## El informe

Reemplaza el formato habitual de la skill. La gravedad sigue siendo la primera línea. Puede pasar de 300 palabras, pero omite las secciones vacías y lo que esté normal resúmelo en una línea.

> 🟡 **Revisa pronto** — una frase con lo principal.
>
> **Vehículo:** marca, modelo, año, motor · protocolo · batería 12.6 V · motor encendido o apagado
>
> **Sistemas**
>
> | Sistema | Estado |
> |---|---|
> | Motor | ⚠️ 1 código |
> | ABS | ✅ Sin códigos |
> | Airbag | ❔ No leído |
>
> **Códigos**
>
> | Código | Sistema | Tipo | Qué significa |
> |---|---|---|---|
> | P0171 | Motor | Guardado | Mezcla pobre, banco 1 |
>
> **Cuadro congelado:** en qué condiciones apareció.
>
> **Datos fuera de rango:** dato, valor y rango normal. "Los demás, normales".
>
> **Pruebas internas:** las que fallan o están justo en el límite.
>
> **Verificación:** lista / no lista, y qué monitores faltan.
>
> **Conclusión:** causas probables (máximo 3) y el primer paso, con su veredicto 💻 / 🔧 / 🏪.

Reglas del informe:

- **✅ solo si el módulo contestó con una lista vacía.** Si no apareció, su lista vino en null o llegó incompleta, es ❔. Un ✅ falso en frenos o airbag puede lastimar a alguien.
- Pon siempre las filas de ABS y airbag, aunque sean ❔, y di por qué no se leyeron.
- Códigos de motor sin respuesta (null) también son ❔, aunque la luz esté apagada.
- Un código es una pista, no una pieza por cambiar: la conclusión lleva la prueba antes que la compra.
- Los rangos salen de [datos-en-vivo](datos-en-vivo.md), los códigos de [codigos](codigos.md) y [codigos-comunes](codigos-comunes.md), y lo propio del modelo de [marcas/](../marcas/).

Al final ofrece lo que sigue en una línea, como el menú de un escáner: ver un dato en vivo, grabar una sonda o borrar códigos.
