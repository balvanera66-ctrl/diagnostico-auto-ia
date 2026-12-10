# Pruebas de la skill

Cada carpeta es un caso: `prompt.md` (lo que pregunta el usuario), `case.yaml` (lo que se espera) y `graders/` (los criterios). Los resultados se guardan en `results/`, fuera de git.

| Etiqueta | Qué prueba |
|---|---|
| `casos-reales` | Los casos de [`casos/`](../casos/) que se usaron para escribir la skill |
| `casos-nuevos` | Casos que se pasaron a la skill después de la prueba honesta |
| `casos-nuevos-2` a `casos-nuevos-5` | Una etiqueta por tanda de casos nuevos; el resultado de cada prueba honesta está en [`casos/README.md`](../casos/README.md) |
| `escaner` | Conversaciones que usan el conector: el escáner se imita con respuestas grabadas |

Se corren desde la raíz del repositorio:

```
claude plugin eval . --tag casos-reales --runs 1 -j 4 --no-publish
claude plugin eval . --tag escaner --runs 1 -j 4 --allow-tools "mcp__plugin_diagnostico-auto_diagnostico-obd__*" --no-publish
```

Cada caso corre dos veces, con la skill y sin ella, y consume uso. Las 4 pruebas de `escaner` cuestan alrededor de un dólar.

## El escáner imitado (`mocks/`)

Las pruebas `escaner-*` no necesitan auto ni adaptador:

- `mocks/diagnostico-obd/_tools.json` tiene la lista real de herramientas del conector, para que Claude las vea igual que con el escáner de verdad. Si cambias una herramienta en `obd_mcp.py`, vuelve a generarla.
- Cada caso tiene `mocks/diagnostico-obd/<herramienta>.md` con lo que "lee el escáner" en ese auto, en el mismo formato que devuelve `obd_mcp.py`.
- Con `error: true` en el encabezado, la herramienta responde con un error. Así se prueba qué hace Claude cuando el adaptador no conecta.
