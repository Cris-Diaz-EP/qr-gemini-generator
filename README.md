# qr-gemini-generator

Generador local y determinista de codigos QR a partir de entradas configuradas en `links.json`, con validacion segura de entradas, nombres de archivo estables y supervision humana (`HITL`).

> **Documentacion del repositorio (en orden):**
> 1. [Guia explicativa](./docs/GUIA_EXPLICATIVA.md)
> 2. [Errores y mejoras](./docs/ERRORES_Y_MEJORAS.md)
> 3. [Pruebas y mediciones](./docs/PRUEBAS_Y_MEDICIONES.md)

## Requisitos
- Python 3.10 o superior.
- Dependencias declaradas en `requirements.txt` (`pip install -r requirements.txt`).
- Git (opcional, para clonar y actualizar el repositorio).

## Instalacion y ejecucion local

1. Clonar el repositorio:
   git clone https://github.com/Cris-Diaz-EP/qr-gemini-generator.git
   cd qr-gemini-generator

2. Instalar dependencias y ejecutar el generador:
   pip install -r requirements.txt
   python generate_qrs.py

## Flujo de generacion y validacion
- Lee la configuracion desde `links.json` y aplica reglas de saneamiento y validacion antes de generar cada codigo QR.
- Normaliza nombres de archivo de forma segura (con *fallback* cuando el nombre queda vacio) y evita colisiones dependientes del orden ante duplicados.
- Informa y omite URLs invalidas o entradas con JSON mal formado con mensajes claros, manteniendo la decision final y verificacion de enlaces bajo supervision humana (`HITL`).

## Estructura del proyecto
- README.md: portada ejecutiva y enlace ordenado a la documentacion en `docs/`.
- docs/GUIA_EXPLICATIVA.md: guia explicativa de uso, reglas de entrada y flujo `HITL`.
- docs/ERRORES_Y_MEJORAS.md: registro de incidencias, diagnostico y mejoras aplicadas.
- docs/PRUEBAS_Y_MEDICIONES.md: ejecucion de pruebas unitarias y mediciones verificadas.
- generate_qrs.py: script principal de generacion de codigos QR.
- links.json: archivo de entrada con enlaces/elementos a procesar.
- requirements.txt: dependencias de Python del proyecto.
- tests/test_generate_qrs.py: suite de 4 pruebas unitarias (`unittest`).

## Pruebas
python -m unittest discover -s tests -v

## Alcance y seguridad
Pensado para ejecucion local y preparacion de activos. Verifica siempre los destinos finales de cada enlace y los archivos generados antes de distribuirlos o publicarlos (`HITL`).

## Autoria y contacto

qr-gemini-generator es una obra original creada y desarrollada por:

**Cristian Felipe Gonzalez Diaz**
*(Identificado como **Cris-Diaz-EP** en entornos tecnicos y de desarrollo)*

- **GitHub:** [@Cris-Diaz-EP](https://github.com/Cris-Diaz-EP)
- **LinkedIn:** [Cristian Felipe Gonzalez Diaz](https://www.linkedin.com/in/cristian-gonzalez-diaz-azimut/)
- **Contacto directo:** [azimut.protocol@proton.me](mailto:azimut.protocol@proton.me)

### Derechos de autor y propiedad intelectual

Copyright (c) 2026 Cristian Felipe Gonzalez Diaz. **Todos los derechos reservados.**

La autoria intelectual, el diseno y los textos de este repositorio pertenecen exclusivamente a Cristian Felipe Gonzalez Diaz. Este repositorio se publica unicamente con fines de demostracion tecnica, evaluacion y portafolio profesional.

**Se permite** su lectura, descarga (clonacion) y uso personal o de evaluacion interna sin fines de lucro, siempre que se conserve intacta la atribucion de autoria original y la integridad de sus reglas.

**Queda prohibido** corromper o alterar su contenido para presentarlo como obra propia, el plagio, la atribucion de autoria ajena, su redistribucion publica o su uso comercial sin autorizacion expresa y por escrito del autor. Consulta el archivo [`LICENSE`](LICENSE).
