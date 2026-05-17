# README.md — Taller DICOM

# Integrantes

* Sofía Morales Arango

---

# Descripción del proyecto

Este proyecto consiste en el desarrollo de una aplicación en Python para la lectura, extracción y procesamiento de archivos médicos en formato DICOM. La aplicación permite automatizar el análisis básico de imágenes médicas utilizando herramientas de informática médica y librerías de software libre.

El programa realiza las siguientes funciones:

* Lectura de archivos DICOM.
* Extracción de metadatos clínicos.
* Creación de un DataFrame usando Pandas.
* Cálculo de intensidad promedio de píxeles usando NumPy.
* Procesamiento de imágenes médicas con OpenCV.
* Ecualización de histograma.
* Detección de bordes con el algoritmo de Canny.
* Guardado de imágenes procesadas.

---

# Librerías utilizadas

* pydicom
* numpy
* pandas
* opencv-python
* matplotlib

---

# ¿Por qué DICOM y HL7 son importantes en salud?

## DICOM

DICOM (Digital Imaging and Communications in Medicine) es el estándar utilizado para almacenar, transmitir y visualizar imágenes médicas como radiografías, tomografías y resonancias magnéticas.

Este estándar permite que equipos médicos de diferentes fabricantes puedan compartir imágenes e información clínica de manera compatible.

Además de la imagen, DICOM almacena metadatos importantes como:

* Nombre del paciente
* Fecha del estudio
* Modalidad médica
* Identificador del estudio

## HL7

HL7 (Health Level Seven) es un estándar utilizado para el intercambio de información clínica y administrativa entre sistemas hospitalarios.

HL7 permite compartir:

* Historias clínicas
* Resultados de laboratorio
* Datos administrativos
* Información de pacientes

## Diferencia entre DICOM y HL7

La principal diferencia es que:

* DICOM está enfocado principalmente en imágenes médicas y sus metadatos.
* HL7 está enfocado en el intercambio de información clínica y administrativa.

Ambos estándares son fundamentales para garantizar interoperabilidad en sistemas de salud.

---

# Ventajas y limitaciones de OpenCV en imágenes médicas

## Ecualización de histograma

### Ventajas

* Mejora el contraste de la imagen.
* Resalta estructuras anatómicas.
* Facilita el análisis visual.
* Puede ayudar como etapa de preprocesamiento.

### Limitaciones

* Puede aumentar el ruido de la imagen.
* En algunos casos altera detalles clínicos importantes.
* No siempre mejora todas las imágenes médicas.

## Detección de bordes con Canny

### Ventajas

* Permite identificar contornos y estructuras anatómicas.
* Facilita la segmentación de regiones.
* Ayuda en análisis computacional de imágenes.

### Limitaciones

* Depende mucho de los umbrales seleccionados.
* Puede detectar ruido como bordes.
* Puede perder estructuras suaves o poco visibles.

## Escenarios clínicos

Estas técnicas pueden ser útiles en:

* Preprocesamiento de radiografías.
* Detección de estructuras anatómicas.
* Sistemas de ayuda diagnóstica.
* Segmentación de tejidos.

Sin embargo, pueden ser perjudiciales si modifican información importante para el diagnóstico médico.

---

# Dificultades encontradas

Durante el desarrollo del proyecto se encontraron algunas dificultades:

* Instalación y configuración del entorno virtual.
* Manejo de errores de librerías.
* Lectura de archivos DICOM sin datos de imagen.
* Diferencias entre archivos DICOM.
* Configuración de OpenCV en Python.

A pesar de estas dificultades, las herramientas de Python facilitaron el procesamiento y análisis de datos médicos gracias a librerías especializadas y de software libre.

---

# Cómo ejecutar el proyecto

## 1. Activar entorno virtual

### Windows

```bash
.\venv\Scripts\Activate
```

## 2. Instalar dependencias

```bash
pip install pydicom numpy pandas opencv-python matplotlib
```

## 3. Ejecutar el programa

```bash
python main.py
```

---

# Mejoras opcionales para el código

## Mejorar el nombre del paciente

En `procesador_dicom.py`, reemplazar:

```python
getattr(dicom, "PatientName", "No disponible")
```

por:

```python
str(getattr(dicom, "PatientName", "No disponible"))
```

Esto hará que el nombre del paciente se vea correctamente en el DataFrame.

---

# Cómo subir el proyecto a GitHub

## Inicializar Git

```bash
git init
```

## Agregar archivos

```bash
git add .
```

## Crear commit

```bash
git commit -m "Primer commit"
```

## Conectar repositorio remoto

```bash
git remote add origin URL_DEL_REPOSITORIO
```

## Subir proyecto

```bash
git push -u origin main
```
