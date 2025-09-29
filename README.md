# Dataset Sintético: Predicción de Deserción Estudiantil

## Descripción General
Este dataset sintético simula datos históricos de estudiantes universitarios para un problema de predicción de deserción en el primer año académico. Fue generado para la Actividad I de Data Mining en la Universidad de La Costa. Contiene *1000 registros* con variables demográficas, académicas y financieras, más la variable de salida binaria (`dropout`: Sí/No).

El dataset se generó usando Python con Pandas y NumPy para simular datos realistas. La variable `dropout` se asigna con probabilidad basada en factores de riesgo (por ejemplo, bajo GPA y bajo nivel socioeconómico aumentan la probabilidad de deserción).

## Variables y Tipos de Datos

- **Demográficas (3 variables):**
  - `age`: Edad al ingreso (int, rango: 17-25, media ~19). Incluye outliers (16, 30).
  - `gender`: Género (categorical: 'M' o 'F', con algunos valores nulos).
  - `place_of_origin`: Lugar de origen (categorical: 'Urbano', 'Rural', 'Semi-urbano').

- **Académicas (3 variables):**
  - `high_school_gpa`: Promedio de secundaria (float, rango: 0-5, media ~3.5). Incluye nulos (~7%) y outliers (0, 5.5).
  - `admission_test_score`: Puntaje de examen de admisión (float, rango: 200-800, media ~600). Incluye outliers (150, 900).
  - `first_semester_gpa`: GPA del primer semestre (float, rango: 0-5, media ~3.2). Incluye nulos (~7%) y outliers.

- **Financieras (4 variables):**
  - `socioeconomic_level`: Nivel socioeconómico (categorical: 'Bajo', 'Medio', 'Alto').
  - `scholarships`: Tiene beca (categorical: 'Sí' o 'No').
  - `loans`: Tiene préstamo (categorical: 'Sí' o 'No').
  - `financial_aid`: Ayuda financiera (float, monto entre 0 y 5000).

- **Variable objetivo:**
  - `dropout`: Indica si el estudiante desertó (categorical: 'Sí' o 'No').

## Introducción de Nulos y Outliers

- Se introdujeron nulos aleatorios en variables numéricas y categóricas para simular datos incompletos.
- Se añadieron outliers en variables numéricas para reflejar casos extremos reales.
- Las variables categóricas se mantienen como strings para facilitar su uso en modelos supervisados.

## Uso

Este dataset puede usarse para entrenar modelos supervisados de clasificación para predecir la deserción estudiantil, evaluar estrategias de retención y realizar análisis exploratorios.