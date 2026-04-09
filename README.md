# Colombia 2026 Poll Intelligence — Web Scraping & Dashboard

Proyecto de web scraping y visualización de datos para el seguimiento de encuestas electorales presidenciales de Colombia 2026. Desarrollado como taller de producción para el curso de Aplicaciones y Procesamiento de Datos.

## ¿Qué hace este proyecto?

El proyecto extrae automáticamente datos de intención de voto de fuentes públicas en internet, los normaliza y los presenta en un dashboard interactivo. El flujo completo va desde la extracción de datos hasta la visualización, pasando por limpieza y almacenamiento en un archivo CSV listo para consulta.

## Notebook: `production_web_scraping_colombia_2026.ipynb`

Este es el archivo principal del proyecto y contiene el pipeline completo de scraping. Está organizado en 9 pasos secuenciales que van desde la configuración del entorno y las librerías, pasando por los scrapers individuales por fuente, la normalización y limpieza de los datos, el guardado en CSV, hasta el análisis final de resultados.

Las fuentes de datos consultadas son el Consejo Nacional Electoral (CNE), CELAG, GAD3 y AtlasIntel. El CNE se consulta mediante requests HTTP con verificación SSL deshabilitada dado que el certificado del sitio presenta problemas de validación. CELAG y GAD3 se extraen usando Playwright, que es una herramienta que controla un navegador real (Chromium) para renderizar el JavaScript de la página, ya que estos sitios bloquean las peticiones simples con error 403 o cargan su contenido de forma dinámica. AtlasIntel se consulta descargando un PDF y extrayendo el texto con pdfplumber, aunque el PDF disponible corresponde al reporte económico Latam Pulse y no contiene datos de intención de voto electoral. ASCOA no está disponible porque su contenido está detrás de un muro de membresía.

Un detalle importante sobre la implementación de Playwright es que en Windows con Python 3.11 dentro de Jupyter existe un conflicto con el event loop de asyncio que impide usar Playwright directamente en el notebook. La solución fue crear un script auxiliar llamado `playwright_fetcher.py` que corre Playwright como subproceso separado, evitando el conflicto y permitiendo que el pipeline funcione correctamente desde el notebook en VSCode.

## Dashboard: `dashboard.py`

El dashboard está construido con Streamlit y lee los datos del archivo `polls_2026.csv` generado por el pipeline. Tiene tres secciones principales. La primera muestra la tabla completa de datos extraídos, filtrable por fuente desde el panel lateral. La segunda presenta un gráfico de barras con el promedio de intención de voto por candidato agregando todas las fuentes seleccionadas. La tercera muestra la evolución temporal de los datos, aunque para ver una tendencia real es necesario correr el pipeline en múltiples fechas distintas.

El dashboard está desplegado en Streamlit Cloud y se puede acceder en https://colombia-polls-2026.streamlit.app

## Instalación y uso local

Para correr el proyecto localmente se deben seguir estos pasos. Primero clonar el repositorio y crear un entorno virtual. Luego instalar las dependencias con `pip install -r requirements.txt` y ejecutar `playwright install chromium` para descargar el navegador. Después abrir y ejecutar todas las celdas del notebook para generar el archivo `polls_2026.csv`. Finalmente correr el dashboard con `streamlit run dashboard.py`, que queda disponible en `http://localhost:8501`.

## Dependencias principales

Las librerías utilizadas en el proyecto son requests y beautifulsoup4 para las peticiones HTTP y el parsing de HTML, playwright para el scraping de sitios con JavaScript, pdfplumber para la extracción de texto desde PDF, pandas para la manipulación y limpieza de datos, streamlit para el dashboard interactivo, pyarrow para el soporte de formato parquet y nest_asyncio para la compatibilidad del event loop en Jupyter.
