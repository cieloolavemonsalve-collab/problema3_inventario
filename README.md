# problema3_inventario
Sistema de gestión de inventario desarrollado en Python para determinar la cantidad de artículos a solicitar
Problema 3 - Inventario y Reabastecimiento de Artículos
Descripción
Este proyecto corresponde a la solución del Problema 3 del Banco de Problemas de la Fase 5 - Evaluación Final del curso Fundamentos de Programación.

El programa permite analizar un inventario de artículos y determinar la cantidad exacta que debe solicitarse para reabastecer aquellos productos cuyo stock actual es inferior al stock mínimo requerido. 【1-a11451】

Autor
Cielo Olave Monsalve

Problema planteado
Se dispone de una matriz con la siguiente información:

Código del artículo
Nombre del artículo
Stock actual
Stock mínimo requerido
El sistema calcula automáticamente la cantidad de unidades que deben solicitarse para mantener el inventario en los niveles mínimos establecidos. 【1-a11451】

Tecnologías utilizadas
Python 3
Visual Studio Code
GitHub
Estructura del proyecto
problema3_inventario.py
README.md
Ejecución
Para ejecutar el programa:

python problema3_inventario.py
Lógica utilizada
Si el stock actual es menor que el stock mínimo requerido:
Cantidad a pedir = Stock mínimo - Stock actual
Si el stock actual es mayor o igual al stock mínimo requerido:
Cantidad a pedir = 0
Esta lógica permite identificar rápidamente los artículos que requieren reabastecimiento. 【1-a11451】

Resultados esperados
El programa muestra una lista con:

Nombre del artículo.
Cantidad exacta que debe solicitarse.
De esta forma se facilita la gestión y control del inventario. 【1-a11451】

Repositorio
Repositorio creado como evidencia de la actividad académica correspondiente a la Fase 5 - Evaluación Final
