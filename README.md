# Taller de Calidad: Pruebas Unitarias y Documentación Profesional

Proyecto de ingeniería de software aplicado a ciencia de datos que transforma el cálculo de métricas de ventas en un módulo reutilizable, documentado con docstrings (estilo Google), versionado con Git y validado mediante pruebas unitarias automatizadas con `pytest`.

## Estructura del Proyecto

```text
taller_calidad_semana15/
├── data/                       # Directorio para archivos de datos (.csv ignorados por Git)
│   └── .gitkeep
├── src/                        # Código fuente del paquete
│   ├── __init__.py
│   └── procesamiento.py        # Lógica principal y función calcular_metricas_ventas
├── tests/                      # Suite de pruebas unitarias
│   └── test_procesamiento.py
├── .gitignore                  # Exclusión de entornos virtuales, cachés y datos
├── README.md                   # Documentación del proyecto
└── requirements.txt            # Dependencias fijadas del proyecto