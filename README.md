# Kalium Integration Engine 🚀

**Kalium Integration Engine** es un motor de ingesta de datos construido bajo los principios de Arquitectura Limpia (Clean Architecture). Este sistema simula un flujo completo ETL (Extract, Transform, Load) que maneja fuentes externas de información multisource (clientes, inventario, etc.), las valida rigurosamente, estandariza y posteriormente almacena el resultado procesado de manera unificada en una base de datos local (SQLite).

## ✨ Características Principales

- **Flujo Modular (ETL):** Procesos totalmente desacoplados en sus respectivas áreas funcionales (`extract`, `validator`, `transform`, `load`).
- **Resiliencia ante Errores:** Si un registro falla durante el proceso de validación o transformación, el sistema no colapsa ni se detiene. El registro se interrumpe y se guarda de forma segura con el estado `FAILED` junto con su respectivo mensaje de error para su posterior revisión (Data Lineage / Traceability).
- **Inyección de Dependencias (DI):** Utilizada internamente en el `IntegrationManager` para abstraer el origen del almacenamiento, desacoplando la lógica de negocio del repositorio físico de datos.
- **Persistencia en SQLite Segura:** Toda la capa de base de datos se maneja a través del Patrón Repositorio y Context Managers nativos de Python (`sqlite3`) permitiendo el manejo automático y seguro de cursores de conexión.

## 🗂 Estructura del Proyecto

```text
KaliumIntegrationEngine/
├── kalium/
│   ├── core/           # Configuración base como scripts de conexión a persistencia local (db.py).
│   ├── models/         # Clases fundamentales del dominio de negocio (ExternalRecord, RecordStatus).
│   ├── modules/        # Capas de Lógica de Negocio (Extract, Transform, Validate, Load).
│   ├── pipeline/       # Orquestador del servicio, unifica los módulos de negocio (IntegrationManager).
│   └── repository/     # Manejador del Patrón Repositorio abstrayendo las sentencias SQL (repository.py).
├── tests/              # Directorio con la suite de pruebas unitarias.
├── .venv/              # Entorno virtual de Python aislado.
└── main.py             # Entry point o script principal ejecutable.
```

## 🚀 Cómo Usar el Sistema (Ejecución)

Todas las dependencias están incluidas nativamente, limitando el requisito primario solo a tener el entorno de Python correctamente levantado.

**Ejecutar el pipeline del proyecto:**
Sitúate dentro de la carpeta raíz del proyecto desde tu consola / terminal y lanza el entry point `main.py` empleando tu entorno virtual:

```bash
.venv\Scripts\python.exe main.py
```

Al lanzar el script, el Motor Kalium se pondrá en marcha e imprimirá el tracking del ciclo de vida de los datos obtenidos en tiempo real (*Extraction*, *Processing*, *Validation*, *Transformation*, *Load*) terminando en un resumen total de Registros Exitosos vs Registros Fallidos.

## 🧪 Pruebas Unitarias (Tests)

El sistema de validación (tests) fue configurado específicamente sobre la librería estándar nativa de Python llamada **`unittest`**. Debido a ello, el proyecto previene el aumento en el peso y dependencias de testing de bibliotecas de terceros (como `pytest`).

Para correr toda tu suite de pruebas desde la terminal en la raíz del proyecto, basta ejecutar:

```bash
.venv\Scripts\python.exe -m unittest discover tests
```

Este comando instruye a Python buscar recursivamente y correr cada test programado dentro del directorio `tests/`, garantizando así la calidad y sanidad (*sanity-checks*) de sub-módulos críticos como tu extractor o transformador de datos de manera automatizada.
