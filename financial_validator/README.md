# Validador de Datos Financieros (Web App)

Esta es una aplicación web moderna y profesional para la validación de datos financieros. 

## Requisitos

- Python 3.8+
- Node.js (opcional, para el servidor de desarrollo del frontend)

## Instalación y Ejecución

Sigue estos pasos para arrancar el sistema completo:

### 1. Iniciar el Backend (Servidor API)
Abre una terminal en la carpeta principal y ejecuta:

```bash
pip install -r requirements.txt
python app.py
```
El servidor estará disponible en `http://localhost:8001`.

### 2. Iniciar el Frontend (Interfaz Web)
Abre **otra** terminal en la carpeta `frontend/` y ejecuta:

```bash
cd frontend
npm install
npm run dev
```
Haz clic en el enlace que aparecerá (usualmente `http://localhost:5173`) para abrir la aplicación en tu navegador.

## Cómo usarlo
1. Arrastra tu archivo CSV o Excel a la zona marcada.
   - *Tip: Puedes usar el archivo de prueba `sample_financial_data.csv` que viene incluido en la carpeta principal.*
2. Revisa la vista previa de errores en pantalla.
3. Descarga el reporte detallado en formato Excel.

## Próximos pasos
Este frontend ha sido diseñado con tecnología web estándar (HTML/JS/CSS) para facilitar su conversión futura a una aplicación móvil (usando Capacitor) o de escritorio (usando Electron).
