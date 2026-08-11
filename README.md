# 🚀 QR Gemini Generator

Generador de códigos QR dinámicos e inteligentes integrando la API de **Google Gemini**.

## 📋 Descripción

Este proyecto combina la capacidad de procesamiento del lenguaje natural de **Google Gemini** con la generación de códigos QR en Python para crear soluciones dinámicas de información estructurada que pueden ser codificadas en imágenes QR (.png).

## 🚀 Características

- Procesa entradas de texto o datos del usuario mediante Gemini AI.
- Estructura y optimiza la información antes de codificarla.
- Genera archivos de imagen QR (.png) listos para producción.

## 🛠️ Requisitos

Dependencias (recomendado incluir en requirements.txt):

```
google-genai
qrcode[pil]
pillow
python-dotenv
```

Variables de entorno necesarias:

- GEMINI_API_KEY — clave de la API de Google Gemini. Debe definirse en un archivo `.env` en la raíz del proyecto (ver sección Configuración).

## 📦 Instalación

1. Clona el repositorio:

```bash
git clone https://github.com/Cris-Diaz-EP/qr-gemini-generator.git
cd qr-gemini-generator
```

2. Instala dependencias:

```bash
pip install -r requirements.txt
```

## ⚙️ Configuración

Crea un archivo `.env` en la raíz del proyecto con la variable de entorno requerida:

```
GEMINI_API_KEY=tu_api_key_aqui
```

Nota: No agregues claves reales al repositorio.

## ▶️ Uso

Ejecuta el script principal del proyecto. Reemplaza `path/to/script.py` por el entrypoint real del repositorio:

```bash
python path/to/script.py
```

El proyecto procesa la entrada mediante Google Gemini y genera una imagen QR en formato PNG con la información resultante.

## 🧪 Ejemplos

[REQUIERE COMPLETAR: Añadir ejemplos concretos de uso, argumentos del script y salida esperada (rutas de archivos, nombres de salida), según la implementación del proyecto.]

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Abre un issue o un pull request describiendo el cambio propuesto.

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Consulta el archivo LICENSE para más detalles (si corresponde).
