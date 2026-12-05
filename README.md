# Fase 5 — Evaluación Final POA | Problema #5

- **Estudiante:** Jordan Vladimir Marles Bonilla
- **Curso:** Fundamentos de Programación (213022) — Grupo `213022_643`
- **Programa:** Ingeniería en Inteligencia Artificial y Ciencia de Datos — UNAD

## Descripción del problema
Se cuenta con una tabla con cuatro registros, en la cual la primera columna guarda el nombre del empleado y las otras columnas corresponden a los días de la semana, de lunes a viernes, donde se registran las horas laboradas por cada empleado. Se debe realizar una clasificación horaria de acuerdo con la cantidad de horas laboradas por cada empleado al finalizar la semana: si es mayor a 40 horas se clasifica como sobretiempo y si es menor o igual a 40 horas se clasifica como horario estándar.

## Estructura del repositorio
El repositorio contiene dos archivos:
- `fase5_problema5_jordan_marles.py`: contiene el código del sistema que se encarga de hacer todo el proceso de validación de tipo de dato, la clasificación horaria e imprime la ficha de cada empleado, con sus funciones, sus ciclos y las estructuras de control necesarias para ejecutar el programa y mostrar la información.
- `README.md`: funciona como ficha técnica que presenta el trabajo en general con mis datos, la descripción del problema, la definición de los archivos en el repositorio, los requisitos y cómo ejecutar el programa, y los casos de prueba.

## Requisitos y cómo ejecutar
Para que un usuario ejecute correctamente este algoritmo en consola, debe tener instalado Python 3 y correrlo con el comando:

```bash
py fase5_problema5_jordan_marles.py
```

## Casos de prueba
| # | Recurso | Lun | Mar | Mié | Jue | Vie | Total esperado | Clasificación esperada |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1 | Pepito Perez | 5 | 5 | 4 | 3 | 2 | 19 | Horario estándar |
| 2 | Junita Hidalgo | 7 | 6 | 5 | 4 | 3 | 25 | Horario estándar |
| 3 | Manilo Fenisio | 8 | 8 | 8 | 8 | 8 | 40 | Horario estándar |
| 4 | Ismael Andante | 10 | 12 | 9 | 11 | 12 | 54 | Sobretiempo |
