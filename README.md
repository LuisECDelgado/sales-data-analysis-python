# Análisis de Ventas con Python

Proyecto de análisis de datos desarrollado con Python, enfocado en la exploración, limpieza, transformación y visualización de datos de ventas de productos tecnológicos.

El objetivo es obtener información relevante sobre los ingresos, costos, ganancias y comportamiento de las ventas, utilizando herramientas de análisis y visualización de datos.

> **Nota:** Este proyecto utiliza un conjunto de datos ficticio.

##  Objetivo del proyecto

Desarrollar un proceso de análisis de datos que permita:

- Explorar y comprender un conjunto de datos de ventas.
- Identificar y revisar valores nulos y registros duplicados.
- Validar y transformar los tipos de datos.
- Calcular ingresos, costos, ganancias y márgenes de rentabilidad.
- Analizar las ventas por producto, categoría, ciudad y vendedor.
- Examinar la evolución mensual de los ingresos.
- Crear visualizaciones y un dashboard general de ventas.

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python | Lenguaje de programación |
| Pandas | Manipulación y análisis de datos |
| Matplotlib | Creación de gráficos |
| Seaborn | Visualización estadística |
| VS Code | Entorno de desarrollo |
| Git | Control de versiones |

## Estructura del proyecto

```text
sales-data-analysis-python/
│
├── data/
│   └── ventas.csv
│
├── notebooks/
│
├── reports/
│   └── graficos/
│       ├── dashboard_ventas.png
│       ├── evolucion_mensual.png
│       ├── ganancias_categoria.png
│       ├── ingresos_ciudad.png
│       ├── ingresos_producto.png
│       └── ingresos_vendedor.png
│
├── src/
│   └── analisis.py
│
├── .gitignore
├── README.md
└── requirements.txt
```

## Proceso de análisis

### 1. Exploración de datos

Se realizó una revisión inicial del conjunto de datos para conocer su estructura, dimensiones, columnas y tipos de datos.

- Registros analizados: 30.
- Columnas: 8.
- Periodo: enero a junio de 2026.

### 2. Limpieza y validación

Se realizaron comprobaciones para verificar la calidad de los datos:

- Valores nulos: 0.
- Registros duplicados: 0.
- Cantidades no válidas: 0.
- Precios no válidos: 0.
- Costos negativos: 0.
- Conversión de la columna de fecha al tipo datetime.

### 3. Transformación de datos

Se crearon nuevas columnas para calcular los indicadores financieros:

- **Ingresos:** cantidad × precio unitario.
- **Costo total:** cantidad × costo unitario.
- **Ganancia:** ingresos − costo total.
- **Margen de ganancia:** ganancia / ingresos × 100.

### 4. Análisis de ventas

Se agruparon los datos para analizar el comportamiento comercial por:

- Producto.
- Categoría.
- Ciudad.
- Vendedor.
- Mes.

## Resultados principales

| Indicador | Resultado |
|---|---:|
| Operaciones | 30 |
| Ingresos totales | 52,510.00 |
| Costos totales | 37,465.00 |
| Ganancia total | 15,045.00 |
| Margen global | 28.65% |

### Principales hallazgos

- **Producto con mayores ingresos:** Laptop, con 27,500.00.
- **Producto con más unidades vendidas:** Mouse, con 55 unidades.
- **Categoría con mayores ingresos:** Computadoras, con 39,400.00.
- **Ciudad con mayores ingresos:** Lima, con 27,285.00.
- **Vendedor con mayores ingresos:** Carlos, con 25,950.00.
- **Mes con mayores ingresos:** marzo de 2026, con 11,140.00.

##  Visualizaciones

### Dashboard general de ventas

![Dashboard general de ventas](reports/graficos/dashboard_ventas.png)

### Evolución mensual de ingresos

![Evolución mensual](reports/graficos/evolucion_mensual.png)

### Ingresos por producto

![Ingresos por producto](reports/graficos/ingresos_producto.png)

### Ganancias por categoría

![Ganancias por categoría](reports/graficos/ganancias_categoria.png)

### Ingresos por ciudad

![Ingresos por ciudad](reports/graficos/ingresos_ciudad.png)

### Ingresos por vendedor

![Ingresos por vendedor](reports/graficos/ingresos_vendedor.png)

## Instalación y ejecución

### Requisitos

- Python 3 instalado.
- Git instalado.
- Visual Studio Code (recomendado).

### 1. Clonar el repositorio

```bash
git clone https://github.com/LuisECDelgado/sales-data-analysis-python.git
```

### 2. Entrar en la carpeta del proyecto

```bash
cd sales-data-analysis-python
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar el análisis

```bash
python src/analisis.py
```

Los gráficos y el dashboard se guardan automáticamente en:

```text
reports/graficos/
```

## Autor

Proyecto personal desarrollado como parte del aprendizaje práctico de Python y análisis de datos, aplicando técnicas de limpieza, transformación, análisis y visualización de información.
