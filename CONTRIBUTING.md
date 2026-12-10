# Cómo contribuir

¡Gracias por sumarte! Este proyecto crece con la experiencia de cada persona que lo prueba en su auto o comparte lo que sabe de mecánica.

## Formas de ayudar

### 1. Probar en tu auto (no hace falta programar)

1. Instala el proyecto siguiendo el [README](README.md).
2. Escanea tu auto con Claude.
3. Agrega una fila en [COMPATIBILIDAD.md](COMPATIBILIDAD.md) con tu auto, tu adaptador y qué funcionó. Si no sabes usar git, llena el formulario [Probé en mi auto](https://github.com/balvanera66-ctrl/diagnostico-auto-ia/issues/new?template=compatibilidad.yml) y alguien lo agrega.

**No publiques tu VIN completo**: con los primeros 10 caracteres alcanza.

### 2. Compartir un caso real (no hace falta programar)

Un caso es un auto que ya se reparó: qué mostraba el escáner, qué se probó y cuál fue la causa confirmada. Es el aporte más valioso, porque enseña a la skill y sirve para probarla.

- **Sin git:** llena el formulario [Compartir un caso real](https://github.com/balvanera66-ctrl/diagnostico-auto-ia/issues/new?template=compartir-caso.yml).
- **Con git:** copia [`casos/_plantilla.md`](casos/_plantilla.md) y abre un *pull request*.

Las reglas y el formato del nombre del archivo están en [`casos/README.md`](casos/README.md).

### 3. Mejorar la skill (conocimiento de diagnóstico)

La carpeta [`skill/diagnostico-auto/`](skill/diagnostico-auto/) es lo que Claude "sabe":

| Archivo | Qué va ahí |
|---|---|
| `SKILL.md` | El método: flujo de trabajo, formato de respuesta y reglas. Cámbialo solo si mejora el método. |
| `referencias/codigos-comunes.md` | Guía por código: definición estándar, causas en orden, prueba clave y veredicto. |
| `referencias/codigos.md` | Estructura de los códigos, combinaciones con causa común y atajos. |
| `referencias/datos-en-vivo.md` | Valores normales, grabaciones y modo 06. |
| `referencias/sintomas.md` | Guía por síntoma, para cuando no hay escáner o no hay códigos. |
| `referencias/pruebas.md` | Pruebas paso a paso: qué se necesita, pasos, cómo leer el resultado y cuidados. |
| `referencias/escaner-o-mecanico.md` | Qué se resuelve con el escáner y qué va al mecánico. |
| `referencias/otros-escaneres.md` | Nombres y unidades de otros escáneres. |
| `referencias/fuentes.md` | Lista numerada de fuentes ([F1], [F2]…) que respaldan los datos. |
| `marcas/<marca>.md` | Fallas típicas por modelo. Lee [`marcas/README.md`](skill/diagnostico-auto/marcas/README.md) para el formato y los estados ("sin verificar" / "confirmado"). |

Puedes agregar:

- Causas típicas de un código según la marca o el motor (ej. "P0171 en VW 1.8T: casi siempre la válvula PCV").
- Códigos del fabricante (P1xxx) con su significado.
- Valores normales de sensores para un motor específico.
- Procedimientos de prueba paso a paso.

Reglas:
- Escribe en español claro, como se lo explicarías a un cliente del taller.
- Solo información que hayas comprobado o que venga de una fuente confiable (agencia de gobierno, fabricante, manual de taller, boletín técnico).
- **Cita la fuente**: agrégala en `referencias/fuentes.md` con el siguiente número libre y márcala en el texto como **[F4]**, **[F5]**… Lo que no tenga fuente se marca como "conocimiento general de taller".
- Pon cada cosa en su archivo. Si agregas un archivo nuevo, enlázalo desde la tabla "Archivos de referencia" de `SKILL.md`, para que Claude sepa cuándo leerlo.
- Las pruebas automáticas revisan que los enlaces de la skill no estén rotos.

### 4. Mejorar el código

El conector es [`obd_mcp.py`](obd_mcp.py) y usa [python-OBD](https://github.com/brendan-w/python-OBD) y el [SDK de MCP](https://github.com/modelcontextprotocol/python-sdk).

1. Prueba tus cambios con el emulador (ver README, "Probar sin auto").
   Para probar la skill y el conector juntos sin instalar nada, abre Claude con `claude --plugin-dir .` desde la carpeta del repositorio.
2. Si agregas una herramienta nueva, agrega también su prueba en `prueba_emulador.py`.
3. Las herramientas que **escriben** en el auto (borrar códigos, activar componentes) siempre deben pedir confirmación, como `borrar_codigos_falla`.

## Pasos para enviar un cambio

1. Haz un *fork* del repositorio.
2. Crea una rama: `git checkout -b agrega-codigos-toyota`.
3. Haz tus cambios y pruébalos.
4. Abre un *pull request* explicando qué cambiaste y por qué.

## Reportar un error

Llena el formulario [Reportar un error](https://github.com/balvanera66-ctrl/diagnostico-auto-ia/issues/new?template=reportar-error.yml). Pide el auto y el adaptador, el sistema operativo, lo que pediste y lo que pasó (con el mensaje de error completo).

## Seguridad

Nunca agregues funciones que desactiven sistemas de seguridad o emisiones, que alteren el odómetro o que modifiquen la programación de la computadora del auto.
