# satellite-portfolio

Mini-simulador de constelación de satélites en Python, con un escenario de vigilancia marítima en el Estrecho de Gibraltar. Usa solo datos abiertos.

En desarrollo.

## Instalación

Requiere Python 3.12 o posterior y [uv](https://docs.astral.sh/uv/).

```bash
uv sync
```

## Tests

```bash
uv run pytest
```

Los tests que necesitan internet se excluyen por defecto. Para lanzarlos:

```bash
uv run pytest -m network
```

## Licencia

MIT
