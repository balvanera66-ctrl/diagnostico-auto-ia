# Códigos de falla

Este archivo explica cómo leer los códigos y cómo se combinan. Para un código concreto (qué significa, causas en orden y la prueba clave), ve a [codigos-comunes](codigos-comunes.md).

## Varios códigos a la vez

Un problema suele disparar varios códigos. Antes de atacar cada uno, busca el que explica a los demás:

| Combinación | Causa raíz probable | Por qué |
|---|---|---|
| P0171/P0174 + P0300–P0308 | Mezcla pobre (aire falso, combustible) | Con mezcla pobre los cilindros fallan. Arregla la mezcla primero. |
| P0171 **y** P0174 (ambos bancos) | Algo común: MAF, fuga grande de vacío, presión de combustible | Si fuera un inyector o una fuga local, fallaría un solo banco. |
| P0420/P0430 + fallos de encendido | Los fallos de encendido | El combustible sin quemar daña el catalizador. Cambiar el catalizador sin arreglar los fallos arruina también el nuevo. |
| P0300 (aleatorio) sin código de cilindro | Algo común a todos: vacío, combustible, MAF, distribución | Una bobina o bujía falla en un solo cilindro. |
| P0128 + ajustes o sonda extraños | El termostato | Con el motor frío, la computadora trabaja en lazo abierto y los demás datos no son confiables. |
| Varios códigos U, P06xx o de sensores sin relación | Batería, alternador o masas (tierras) | Un voltaje bajo o inestable confunde a todos los módulos. Revisa la batería y las conexiones antes que los sensores. |
| Varios códigos de luces (B) del **mismo lado** del auto | Conector, tierra o arnés de esa calavera o faro | Es raro que se dañen varios circuitos a la vez. Revisa el conector (agua, terminales verdes o quemadas) y mide 12 V y tierra antes de comprar la calavera. Si no enciende el freno o la direccional, no conviene manejar. |

## Estructura de los códigos

- **P0xxx** = genérico (igual en todas las marcas) · **P1xxx** = del fabricante (busca el significado según la marca).
- P01xx–P02xx combustible y aire · P03xx encendido y fallos de cilindro (P0301 = cilindro 1) · P04xx emisiones (EGR, EVAP, catalizador) · P05xx velocidad y ralentí · P06xx computadora · P07xx transmisión.
- **C** = chasis (ABS) · **B** = carrocería (airbag) · **U** = comunicación entre módulos. El ELM327 genérico normalmente **no** lee los módulos ABS ni airbag: dilo si el síntoma apunta allí.
- **Pendiente** = se detectó una vez y todavía no enciende la luz. **Guardado** = confirmado. Un pendiente que aparece justo después de una reparación indica que la falla sigue.
- **Permanente** (`codigos_permanentes`, autos de 2010 en adelante, aproximadamente) = no se borra con el escáner ni desconectando la batería. Lo quita la propia computadora cuando repite la prueba y sale bien (conocimiento general de taller). Si hay permanentes pero no guardados, alguien borró los códigos y la reparación todavía no está comprobada.

## Cero códigos no siempre es cero

- **Mira `DISTANCE_SINCE_DTC_CLEAR`** (datos en vivo): son los km desde el último borrado. Si son pocos, "sin códigos" y los monitores incompletos no prueban nada: falta manejar. Si hay códigos guardados con pocos km, volvieron pronto o el borrado no llegó a ese módulo; no des por hecho ninguna de las dos.
- **La lectura estándar puede dar 0 y haber un código del fabricante.** `escanear_modulos` pregunta de otra forma y puede mostrarlo, incluso en el motor. Si hay síntomas y `leer_codigos_falla` sale vacío, úsalo.

## Fallas frecuentes (atajos)

- **P0300–P0308 (fallos de encendido)**: intercambia la bobina o la bujía con otro cilindro. Si el código se muda de cilindro, era esa pieza. Si no se muda, revisa el inyector y después la compresión.
- **P0171/P0174 (mezcla pobre)**: primero busca fugas de vacío (mangueras, junta del múltiple, PCV); después limpia el MAF y luego mide la presión de combustible. Excepción: si el ralentí es normal y el MAF lee bajo, empieza por limpiar el MAF (ver [datos en vivo](datos-en-vivo.md)).
- **P0420 (catalizador)**: antes de condenarlo, descarta fallos de encendido, sonda O2 trasera dañada y fugas de escape. Un catalizador es caro: confírmalo con una grabación.
- **P0128 (termostato)**: el motor no llega a temperatura; casi siempre es el termostato.
- **P0442/P0455/P0456 (EVAP)**: revisa primero la tapa del tanque de combustible.
- **P0101 (MAF)**: limpia el MAF con limpiador específico y revisa que no entre aire entre el MAF y el cuerpo de aceleración.
