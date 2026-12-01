# key_Words_and_products
Reverse engineering the sales/marketing funnel for an SMB
(Small and Medium-sized Business)
---
# Flujo de Captura y Sincronización de Datos

Este repositorio almacena las exportaciones versionadas de datos crudos y del diccionario de datos provenientes de **Google Sheets**, sincronizadas automáticamente mediante **GitHub Actions**.

## Estructura del repositorio

```text
.
├── .github/
│   └── workflows/
│   |    └── sync-sheets.yml                 # Descarga los CSV desde Google Sheets y publica cambios
|   └─────── scripts/
|            └───generate_capture_chart.py   # Identificará cuantos registros faltan por realizarce
├── data/
│   ├── data_dictionary.csv                  # Definición de columnas y reglas (exportado de la pestaña "data_dictionary")
│   └── raw_data.csv                         # Datos capturados por el equipo (exportado de la pestaña "raw_data")
└── README.md                                # Documentación del proyecto
```
.github/

Su función será:
- Leer data/raw_data.csv.
- Identificar la columna contributor.
- Excluir la fila de diccionario.
- Contar cuántos registros tienen contenido.
- Contar cuántos están pendientes.
- Calcular el porcentaje de captura.
- Generar estado-captura.png.

## Wiki
La página muestra:
- Porcentaje de registros capturados.
- Cantidad de artículos registrados.
- Cantidad de registros pendientes.
- Total de registros esperados.
