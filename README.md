# Análisis de Comercio Internacional: Números Índice aplicados a la Exportación de Frutas

Este proyecto implementa un sistema en **Python** utilizando **Pandas** para calcular y analizar la evolución macroeconómica de las exportaciones de fruta mediante **Números Índice**. 

El análisis se centra en descomponer las variaciones de valor en efectos de **Precio** y **Cantidad (Volumen)** utilizando las metodologías clásicas de **Laspeyres** y **Paasche**, tomando un año base para evaluar el crecimiento real del sector frente al impacto inflacionario o cambiario internacional.

## 📐 Marco Teórico Matemático

Para evitar las distorsiones que genera mirar solo el valor total en dólares, el script calcula de forma automatizada:

* **Índice de Precios de Laspeyres ($I_{PL}$):** Evalúa el cambio en los precios manteniendo fija la canasta de bienes del año base.
* **Índice de Cantidades de Laspeyres ($I_{QL}$):** Mide el crecimiento del volumen físico exportado valorado a los precios del año base.
* **Índice de Precios de Paasche ($I_{PP}$):** Mide la variación de precios utilizando como ponderación las cantidades del año actual.
* **Índice de Cantidades de Paasche ($I_{QP}$):** Mide el volumen físico utilizando los precios del año actual como referencia.

## 📊 Estructura de Datos del Proyecto

El sistema procesa información comercial estructurada en tres ejes clave mediante archivos CSV extraídos de `expo_fruta.xls`:
1.  **Por Fruta:** Datos desagregados por tipo de producto (precios unitarios y toneladas).
2.  **Por País:** Análisis de los principales mercados de destino de la producción nacional.
3.  **Hoja General:** Consolidado histórico de transacciones.

## 🛠️ Tecnologías Utilizadas
- **Python 3**
- **Pandas:** Para la manipulación, alineación de matrices de precios/cantidades y limpieza de series temporales.
- **Openpyxl / CSV modules:** Para la ingesta eficiente de los datos de comercio exterior.

## 🚀 Cómo Ejecutar el Análisis
1. Clona este repositorio en tu máquina local.
2. Asegúrate de tener los archivos `.csv` o el archivo `expo_fruta.xls` en la raíz del directorio.
3. Instala las dependencias necesarias:
   ```bash
   pip install pandas xlrd openpyxl
