<!-- Markdown
# Laboratorio Final CENGOTEC - Automatización con Playwright

Este proyecto implementa una suite de pruebas automatizadas utilizando **Playwright** y **Pytest** para verificar la funcionalidad de la tienda [https://storedemo.testdino.com/](https://storedemo.testdino.com/).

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
Instala todas las librerías necesarias utilizando el archivo de requerimientos:

Bash
# Instalar dependencias
pip install -r requirements.txt

# Instalar los navegadores de Playwright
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
Nota: Una vez ejecutado el comando, busca el archivo report.html que se generó en la carpeta raíz y ábrelo con cualquier navegador.

Estructura del Proyecto
pages/: Contiene las clases de los objetos de página (Page Object Model).

test/: Contiene los archivos de prueba (test_*.py).

pytest.ini: Archivo de configuración de Pytest.

Evidencias
Planeación: El documento Casos de Prueba.pdf (o el formato correspondiente) en la raíz del repositorio contiene la planeación de los 13 casos de prueba requeridos.

Resultados: El archivo report.html sirve como evidencia de la ejecución exitosa de la suite de pruebas. -->