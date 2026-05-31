Markdown
# Laboratorio Final CENGOTEC - Automatización con Playwright

Este proyecto implementa un suite de pruebas automatizadas utilizando **Playwright** y **Pytest** para verificar la funcionalidad de la tienda `https://storedemo.testdino.com/`.

## Configuración del entorno (Instalación desde cero)

Sigue estos pasos en tu terminal (CMD o PowerShell) dentro de la carpeta del proyecto:

### 1. Crear y activar el entorno virtual
Es necesario para mantener las dependencias aisladas:

```bash
# Crear entorno
python -m venv venv

# Activar en Windows
.\venv\Scripts\activate
2. Instalar dependencias
Instala los frameworks de pruebas y el generador de reportes:

Bash
pip install playwright pytest pytest-playwright pytest-html
3. Instalar navegadores de Playwright
Descarga los binarios necesarios para ejecutar los navegadores:

Bash
playwright install
Ejecución de pruebas
Ejecutar todas las pruebas
Para verificar que todo funciona correctamente:

Bash
pytest
Generar reporte HTML
Para generar el reporte visual requerido en el laboratorio:

Bash
pytest --html=report.html
Nota: Una vez ejecutado el comando anterior, busca el archivo report.html que se generó en la carpeta raíz de tu proyecto y ábrelo con cualquier navegador (Chrome, Edge, etc.) para ver los resultados.

Estructura del Proyecto
pages/: Contiene las clases de los objetos de página (Page Object Model).

test/: Contiene los archivos de prueba (test_*.py).

report.html: Reporte generado tras la ejecución de las pruebas.

pytest.ini: Archivo de configuración de Pytest.