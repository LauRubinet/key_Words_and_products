# key_Words_and_products
Reverse engineering for funnel analysis for an SMB (Small and Medium-sized Business)
---
# Flujo de Captura y Sincronización de Datos

Este repositorio almacena las exportaciones versionadas de datos crudos y del diccionario de datos provenientes de **Google Sheets**, sincronizadas automáticamente mediante **GitHub Actions**.

## Estructura del repositorio

```text
.
├── .github/
│   └── workflows/
│       └── sync-sheets.yml     # Descarga los CSV desde Google Sheets y publica cambios
├── data/
│   ├── data_dictionary.csv     # Definición de columnas y reglas (exportado de la pestaña "data_dictionary")
│   └── raw_data.csv            # Datos capturados por el equipo (exportado de la pestaña "raw_data")
└── README.md                   # Documentación del proyecto
```
