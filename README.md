# DorkSite

Herramienta para hacer Google Dorking usando Google Custom Search API y luego escanear las URLs con sqlmap en paralelo.

## Requisitos

```bash
pip install -r requirements.txt
```

Dependencias clave:
- google-api-python-client
- PyYAML
```

## Uso

1. Configura un entorno virtual (opcional pero recomendado):

```bash
cd DorkSite
python -m venv venv
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate   # Windows
```

2. Instala dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecuta DorkSite:

```bash
python dorksite.py
```

4. Desde el menú:
   - Agrega tus Google API Keys y CSE-ID.
   - Escanea un archivo de dorks (ej: `/home/tuusuario/Escritorio/dorks.txt`).
   - DorkSite buscará URLs con Google y lanzará sqlmap contra cada una.

Los resultados se guardan en `data/results` y un resumen en `data/results.txt`.
Historial de dorks y URLs se guarda en `data/dork_history.log` y `data/url_history.log`.
