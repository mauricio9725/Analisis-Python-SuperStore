# 📊 Análisis de Datos — SuperStore Orders

## Descripción
Análisis exploratorio y limpieza de datos completo sobre un dataset de ventas globales (SuperStore), usando Python con pandas y numpy. El proyecto cubre desde la limpieza de datos crudos hasta consultas analíticas avanzadas y visualización.

## ¿Qué hace este proyecto?

### 🔧 Limpieza de datos
- Normalización de fechas en múltiples formatos (`dd/mm/yyyy`, `dd-mm-yyyy`)
- Limpieza de strings: strip, title case, caracteres especiales
- Conversión de tipos: fechas, numéricos, strings
- Detección y eliminación de duplicados
- Manejo de valores nulos

### 📈 Análisis (15 consultas)
**Básicas:**
- Total de ventas por categoría
- Pedidos por segmento
- Promedio de profit por región
- Top 5 países con más ventas
- Pedidos por año

**Intermedias:**
- Ventas y profit por categoría (multi-métrica)
- Top 3 sub-categorías con más pérdidas
- Promedio de días de envío por modalidad
- Participación de ventas por segmento
- Top 5 clientes por profit acumulado

**Avanzadas:**
- Análisis Pareto: % de clientes que generan el 80% del profit
- Crecimiento porcentual de ventas año a año (YoY)
- Margen por mercado (profit/ventas)
- Top 5 productos con alto volumen pero profit negativo
- Estacionalidad de ventas por mes + visualización

### 📊 Visualización
Gráfica de barras con ventas históricas por mes usando matplotlib.

## Stack usado
- Python 3.x
- pandas
- numpy
- matplotlib

## Dataset
SuperStore Orders — dataset público de ventas globales con órdenes, clientes, productos, regiones y métricas financieras.

## Autor
**Hernán Mauricio Bustos** — BI Senior | [LinkedIn](https://www.linkedin.com/in/mauricio-bustos-588bb1116/) | [Portfolio](https://mauricio9725.github.io)
