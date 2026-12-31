# Diagnóstico de autos con IA (OBD2 + Claude)

Proyecto abierto y comunitario para que la IA ayude a diagnosticar fallas de autos usando un escáner OBD2 **ELM327** barato.

Claude lee la computadora del auto (códigos de falla, sensores en vivo, freeze frame) y los interpreta como un mecánico: explica qué significa cada código, ordena las causas de la más probable y barata a la menos probable y te da pruebas para confirmar la falla antes de cambiar piezas.

> **Estado: experimental.** Probado con un emulador de ELM327 y en tres autos reales, siempre con el mismo adaptador clon (ver [COMPATIBILIDAD.md](COMPATIBILIDAD.md)); hacen falta pruebas en más autos y con otros adaptadores. ¡Ahí es donde entras tú! Mira [Cómo contribuir](#cómo-contribuir).

## Partes del proyecto

| Archivo | Qué es |
|---|---|
| [`obd_mcp.py`](obd_mcp.py) | **Conector MCP**: permite que Claude hable con el adaptador ELM327 |
| [`skill/diagnostico-auto/`](skill/diagnostico-auto/) | **Skill**: el método de diagnóstico (`SKILL.md`), referencias de códigos y datos en vivo, y fallas típicas por marca (`marcas/`) |
| [`casos/`](casos/) | Autos reparados con la causa confirmada: enseñan a la skill y sirven para probarla |
| [`evals/`](evals/README.md) | Preguntas de prueba para la skill y sus resultados |
| [`COMPATIBILIDAD.md`](COMPATIBILIDAD.md) | Autos y adaptadores probados por la comunidad |
| [`herramientas/nhtsa_resumen.py`](herramientas/nhtsa_resumen.py) | Descarga los llamados a revisión y las quejas de la NHTSA de un modelo, para escribir los archivos de marca |
| [`herramientas/nhtsa_boletines.py`](herramientas/nhtsa_boletines.py) | Busca los boletines técnicos y las extensiones de garantía de un modelo en los datos de la NHTSA |
| [`prueba_emulador.py`](prueba_emulador.py) | Prueba sin auto, contra un emulador |

La skill también sirve **sin el conector**: copia o fotografía lo que muestra cualquier escáner y Claude lo analiza.

## Qué sabe la skill

- **Fallas típicas** de Chevrolet, Dodge/Chrysler/RAM, Fiat, Ford, Honda, Hyundai/Kia, Jeep, Mazda, Mitsubishi, Nissan, Peugeot, Renault, Seat, Suzuki, Toyota y Volkswagen. Incluye modelos que no se venden en EE. UU., como NP300, Hilux, Vento, Gol, Avanza, Hiace y City.
- **Llamados a revisión y boletines** de la NHTSA (EE. UU.) y de Profeco (México). Que un modelo aparezca no significa que tu auto esté incluido: se confirma con el VIN.
- **Cuándo no manejar:** ante frenos, sobrecalentamiento, luz de aceite o check engine parpadeando, dice que no manejes y ofrece alternativas.
- **Híbridos y eléctricos:** avisa del alto voltaje y no da pasos para trabajar en él.

Cada dato dice si viene de una fuente oficial, de un caso confirmado o si está sin verificar. Las pruebas de la skill, con sus fallos, están en [`evals/`](evals/README.md).

## Herramientas que tiene Claude

| Herramienta | Qué hace |
|---|---|
| `estado_conexion` | Conecta y muestra el protocolo, el VIN y el voltaje de la batería |
| `leer_codigos_falla` | Códigos guardados, pendientes y permanentes, luz check engine y monitores |
| `leer_datos_en_vivo` | Todos los sensores del motor que el auto soporta: RPM, temperatura, ajustes de combustible, sondas O2, MAF, etc. |
| `grabar_datos` | Graba sensores varios segundos: mínimo, máximo, promedio y cruces de la sonda O2 (detecta sondas lentas, catalizador agotado y ralentí inestable) |
| `leer_pruebas_monitores` | Pruebas internas de la computadora (modo 06): fallos de encendido por cilindro antes de que aparezca el código, y catalizador, sondas, EVAP y EGR con sus límites. En autos anteriores a CAN (aprox. 2008) no hay fallos por cilindro y las pruebas salen con número, sin nombre |
| `leer_freeze_frame` | Cómo estaba el motor cuando apareció la falla |
| `escanear_modulos` | Busca otros módulos (ABS, airbag, transmisión, carrocería) y lee sus códigos, sin borrar nada. Solo en autos CAN (aprox. 2008 en adelante) y GM con J1850 VPW, y solo los módulos que usan el método estándar. **Probado con respuestas simuladas. Algunos adaptadores clon no dejan elegir el módulo: en ese caso lee solo el motor y lo avisa** |
| `borrar_codigos_falla` | Borra los códigos, siempre pidiendo confirmación antes |

## Instalación

Requisitos: [Claude Code](https://claude.com/claude-code), [uv](https://docs.astral.sh/uv/) y un adaptador ELM327 (USB, Bluetooth o WiFi). No hace falta instalar Python: uv descarga el que necesita el conector.

### Opción 1: como plugin de Claude Code (recomendada)

1. Instala uv (una sola vez):
   - **Windows**: `winget install astral-sh.uv`
   - **Mac**: `brew install uv`
   - **Linux**: `curl -LsSf https://astral.sh/uv/install.sh | sh`

   Cierra la terminal, abre otra y descarga lo que usa el conector (unos 140 MB en disco). Al terminar dice `Listo`:
   ```bash
   uv run --no-project --with "obd==0.7.3" --with "mcp>=2.0,<3" python -c "print('Listo')"
   ```
2. Busca el puerto de tu adaptador:
   - **Windows**: Administrador de dispositivos → Puertos (COM y LPT), por ejemplo `COM3`.
   - **Linux**: `/dev/ttyUSB0` o `/dev/rfcomm0`. **Mac**: `/dev/tty.usbserial-*`.
   - **WiFi**: `socket://192.168.0.10:35000`.
3. En Claude Code, instala el plugin:
   ```
   /plugin install diagnostico-auto --marketplace balvanera66-ctrl/diagnostico-auto-ia
   ```
   En versiones anteriores a la 2.1.275, en dos pasos:
   ```
   /plugin marketplace add balvanera66-ctrl/diagnostico-auto-ia
   /plugin install diagnostico-auto@diagnostico-auto-ia
   ```
4. El plugin tiene dos opciones. Puedes dejarlas vacías y cambiarlas después, dentro de Claude Code, con `/plugin configure diagnostico-auto@diagnostico-auto-ia`:
   - **Puerto del adaptador**: el del paso 2. Vacío = buscarlo solo.
   - **Velocidad**: solo si la autodetección falla (`38400` o `115200`).
5. Reinicia Claude Code y escribe `/mcp`: `diagnostico-obd` debe aparecer conectado, aunque el adaptador no esté enchufado. Si la primera vez falla por tiempo, reconéctalo desde ahí: el segundo arranque es más rápido.

El plugin trae la skill y el conector, y se actualiza con `/plugin update diagnostico-auto`.

**Para probarlo sin instalar nada** (por ejemplo, si vas a contribuir), clona el repositorio y abre Claude con el plugin cargado solo para esa sesión:
```bash
claude --plugin-dir /ruta/al/repo
```

### Opción 2: instalación manual

1. Instala uv como en el paso 1 de la opción 1 y clona este repositorio.
2. Registra el conector (cambia el puerto y la ruta por los tuyos):
   ```bash
   claude mcp add diagnostico-obd --scope user -e OBD_PORT=COM3 -- uv run --script "/ruta/al/repo/obd_mcp.py"
   ```
   Si no pones `OBD_PORT`, el conector busca el adaptador solo.
3. Copia `skill/diagnostico-auto` en `~/.claude/skills/` (en Windows: `%USERPROFILE%\.claude\skills\`).
4. Reinicia Claude.

**Claude Desktop:** agrega esto en `claude_desktop_config.json` y copia la skill igual que en el paso 3:
```json
{ "mcpServers": { "diagnostico-obd": {
    "command": "uv",
    "args": ["run", "--script", "/ruta/al/repo/obd_mcp.py"],
    "env": { "OBD_PORT": "COM3" } } } }
```

## Uso

1. Enchufa el ELM327 en el puerto OBD2 del auto (normalmente debajo del volante).
2. Pon la llave en ON o enciende el motor. Para los datos en vivo conviene el motor caliente.
3. Pídele a Claude, por ejemplo: *"Escanea el auto, es un Chevrolet Aveo 2012 1.6, tironea al acelerar"*.

## Si no conecta

- Pídele a Claude *"revisa la conexión del escáner"*: el conector dice qué puertos ve en la PC y si el problema es el puerto, el adaptador o la llave del auto.
- **Si `/mcp` muestra `diagnostico-obd` con error**, casi siempre falta uv: escribe `uv --version` en una terminal nueva. Si no lo encuentra, instálalo y reinicia Claude Code.
- Revisa el puerto y que ninguna otra app (Torque, ScanMaster) lo esté usando.
- Si la autodetección de velocidad falla, pon `38400` (o `115200`) en la opción **Velocidad** del plugin, o agrega `-e OBD_BAUD=38400` en la instalación manual.
- Los clones baratos de ELM327 "v2.1" a veces fallan con autos CAN. Los de chip PIC18F25K80 o los OBDLink funcionan mejor.
- **Si no aparece el ABS, el airbag o la transmisión**, no significa que estén sanos: `escanear_modulos` solo lee los módulos que usan el método estándar, en autos CAN y GM con J1850 VPW. Para los demás hace falta un escáner de la marca o multimarca.

## Probar sin auto

```bash
pip install "obd==0.7.3" "mcp>=2.0,<3" ELM327-emulator
elm -n 35000 -s car          # déjalo corriendo en una terminal
python prueba_emulador.py    # en otra terminal
```

## Cómo contribuir

Toda ayuda suma, aunque no programes:

- 🚗 **Prueba en tu auto** y agrega el resultado a [COMPATIBILIDAD.md](COMPATIBILIDAD.md).
- 🧾 **Comparte un caso real**: un auto que ya se reparó, con lo que mostraba el escáner y la causa confirmada. Basta con llenar el formulario [Compartir un caso real](https://github.com/balvanera66-ctrl/diagnostico-auto-ia/issues/new?template=compartir-caso.yml).
- 🔧 **Comparte tu experiencia de mecánico**: causas típicas de un código en una marca, valores normales, trucos de diagnóstico. Todo eso va en la skill.
- 🐛 **Reporta errores** abriendo un *issue*.
- 💻 **Mejora el código**: nuevos sensores, soporte de más módulos, pruebas.

Lee [CONTRIBUTING.md](CONTRIBUTING.md) para ver los pasos.

## Aviso

Esta herramienta orienta el diagnóstico; no reemplaza a un mecánico. Las fallas de frenos, dirección, airbag o fugas de combustible deben revisarse en un taller. Úsala bajo tu propia responsabilidad.

## Licencia

[MIT](LICENSE)
[![M8ven Score](https://m8ven.ai/badge/mcp/balvanera66-ctrl-diagnostico-auto-ia-vjm4vs?v=5ece0d1b12efb54f469b1cd90344fd8e)](https://m8ven.ai/mcp/balvanera66-ctrl-diagnostico-auto-ia-vjm4vs?s=readme)
