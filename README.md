# 📊 Proyecto: Mi Análisis Tienda

Proyecto de **análisis de datos en Python** utilizando la librería **Pandas**, orientado a la limpieza, combinación y análisis de información proveniente de múltiples fuentes, siguiendo buenas prácticas de desarrollo y control de versiones.

---

## 🎯 Objetivo del Proyecto

Simular un escenario real de análisis de datos en una tienda, donde la información se encuentra distribuida en diferentes archivos y es necesario:

1. Cargar los datos correctamente
2. Limpiarlos y estandarizarlos
3. Enriquecer la información mediante uniones (merge)
4. Analizar los datos para responder preguntas de negocio

**Pregunta principal de negocio:**

> ¿Cuántos productos se han vendido en total por ciudad?

---

## 🧠 Flujo de Trabajo Aplicado

El proyecto sigue el flujo profesional de análisis de datos:

**Diagnosticar → Limpiar → Enriquecer → Analizar**

Este enfoque garantiza datos confiables y resultados correctos.

---

## 🗂️ Estructura del Proyecto

```
mi_analisis_tienda/
│
├── data/
│   ├── clientes.csv        # Información de clientes
│   └── ventas.csv          # Información de ventas
│
├── src/
│   ├── __init__.py
│   └── limpieza.py         # Funciones reutilizables de limpieza
│
├── analisis.py             # Script principal de análisis
├── README.md               # Documentación del proyecto
└── .gitignore              # Archivos ignorados por Git
```

---

## 📁 Descripción de los Archivos

### `data/clientes.csv`

Contiene información básica de los clientes:

* ID del cliente
* Nombre
* Ciudad

Incluye inconsistencias intencionales para aplicar limpieza de datos.

---

### `data/ventas.csv`

Contiene información de las ventas realizadas:

* ID de la venta
* ID del cliente
* Producto
* Cantidad

Incluye valores nulos para simular datos reales.

---

### `src/limpieza.py`

Módulo que contiene funciones reutilizables para la preparación de datos:

* `cargar_datos()`
* `manejar_nulos()`
* `estandarizar_texto()`
* `limpieza_especifica_cantidad()`

Permite mantener el código limpio y modular.

---

### `analisis.py`

Script principal donde se ejecuta el análisis completo:

1. Carga de datasets
2. Diagnóstico con `.info()`
3. Limpieza de datos
4. Unión de tablas con `merge`
5. Análisis con `groupby`
6. Impresión de resultados en consola

---

## ⚙️ Requisitos

* Python 3.x
* Pandas

---

## ▶️ Instalación y Ejecución

### 1️⃣ Crear entorno virtual

```bash
python -m venv .venv
```

### 2️⃣ Activar entorno virtual

**Windows**

```bash
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 3️⃣ Instalar dependencias

```bash
pip install pandas
```

### 4️⃣ Ejecutar el proyecto

```bash
python analisis.py
```

---

## 📈 Resultado Esperado

El programa imprime en consola el total de productos vendidos por ciudad, por ejemplo:

```text
VENTAS TOTALES POR CIUDAD
bogotá      3
medellín    5
cali        0
```

---

## 🧠 Aprendizajes Clave

* Importancia de la limpieza de datos antes del análisis
* Uso de `merge` para enriquecer información
* Aplicación de `groupby` para responder preguntas de negocio
* Organización del código mediante modularización
* Uso de buenas prácticas de desarrollo y Git

---

## 🚀 Posibles Mejoras

* Incorporar visualizaciones (gráficos)
* Agregar más fuentes de datos
* Exportar reportes
* Automatizar validaciones
* Publicar el proyecto en GitHub como portafolio

---

## 👨‍💻 Autor

**David Cuartas**
Estudiante de Desarrollo de Software
