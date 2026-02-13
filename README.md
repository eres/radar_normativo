# radar_normativo (v0.1)

Estructura minima y modular para un radar normativo semanal.

## Objetivo de esta version

- Separar responsabilidades por capa.
- Definir contratos de datos claros entre modulos.
- Leer fuentes desde YAML.
- Obtener HTML con `requests` + `BeautifulSoup`.
- Generar reporte Markdown.

No incluye funcionalidades avanzadas en esta version.

## Estructura

- `config/sources.yaml`: listado de fuentes.
- `prompts/analizador_base.txt`: prompt base de analisis.
- `src/fetch.py`: capa de obtencion y parseo HTML.
- `src/extract.py`: capa de extraccion de items.
- `src/analyze.py`: capa de analisis (placeholder v0.1).
- `src/report.py`: capa de generacion de Markdown.
- `src/run_weekly.py`: orquestador semanal.
- `requirements.txt`: dependencias.
- `.env.example`: variables de entorno de ejemplo.

## Contratos entre capas

- `fetch.py` retorna `FetchResult`.
- `extract.py` recibe `FetchResult` y retorna `list[ExtractedItem]`.
- `analyze.py` recibe `list[ExtractedItem]` y retorna `list[AnalyzedItem]`.
- `report.py` recibe `list[AnalyzedItem]` y retorna `str` en Markdown.

## Uso rapido

1. Crear entorno virtual e instalar dependencias:
   - `pip install -r requirements.txt`
2. Copiar variables:
   - `cp .env.example .env`
3. Ejecutar pipeline:
   - `python src/run_weekly.py`

El reporte se guarda en la carpeta configurada por `OUTPUT_DIR` (por defecto, `reports/`).
