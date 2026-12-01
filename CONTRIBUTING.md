# Cómo contribuir

¡Gracias por sumarte! Este proyecto crece con la experiencia de cada persona que lo prueba en su auto o comparte lo que sabe de mecánica.

## Formas de ayudar

### 1. Probar en tu auto (no hace falta programar)

1. Instala el proyecto siguiendo el [README](README.md).
2. Escanea tu auto con Claude.
3. Agrega una fila en [COMPATIBILIDAD.md](COMPATIBILIDAD.md) con tu auto, tu adaptador y qué funcionó. Si no sabes usar git, abre un *issue* con esos datos y alguien lo agrega.

**No publiques tu VIN completo**: con los primeros 10 caracteres alcanza.

### 2. Mejorar la skill (conocimiento de diagnóstico)

El archivo [`skill/diagnostico-auto/SKILL.md`](skill/diagnostico-auto/SKILL.md) es lo que Claude "sabe". Puedes agregar:

- Causas típicas de un código según la marca o el motor (ej. "P0171 en VW 1.8T: casi siempre la válvula PCV").
- Códigos del fabricante (P1xxx) con su significado.
- Valores normales de sensores para un motor específico.
- Procedimientos de prueba paso a paso.

Reglas:
- Escribe en español claro, como se lo explicarías a un cliente del taller.
- Solo información que hayas comprobado o que venga de una fuente confiable (manual de taller, boletín técnico). Si es posible, menciona la fuente en la descripción del *pull request*.
- Mantén el archivo ordenado: si una sección crece mucho, propón separarla en un archivo aparte dentro de `skill/diagnostico-auto/` y enlázalo desde `SKILL.md`.

### 3. Mejorar el código

El conector es [`obd_mcp.py`](obd_mcp.py) y usa [python-OBD](https://github.com/brendan-w/python-OBD) y el [SDK de MCP](https://github.com/modelcontextprotocol/python-sdk).

1. Prueba tus cambios con el emulador (ver README, "Probar sin auto").
2. Si agregas una herramienta nueva, agrega también su prueba en `prueba_emulador.py`.
3. Las herramientas que **escriben** en el auto (borrar códigos, activar componentes) siempre deben pedir confirmación, como `borrar_codigos_falla`.

## Pasos para enviar un cambio

1. Haz un *fork* del repositorio.
2. Crea una rama: `git checkout -b agrega-codigos-toyota`.
3. Haz tus cambios y pruébalos.
4. Abre un *pull request* explicando qué cambiaste y por qué.

## Reportar un error

Abre un *issue* con:
- Auto (marca, modelo, año, motor) y adaptador.
- Sistema operativo.
- Lo que pediste y lo que pasó (copia el mensaje de error).

## Seguridad

Nunca agregues funciones que desactiven sistemas de seguridad o emisiones, que alteren el odómetro o que modifiquen la programación de la computadora del auto.
