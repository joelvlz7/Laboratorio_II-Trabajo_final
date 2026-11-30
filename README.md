# Laboratorio_II-Trabajo_final
Trabajo final de la materia Laboratorio II de la Facultad de Cs. Exactas de la Universidad Nacional de Salta. Trabajo sobre el tiempo de uniformización de una barra aislada
# Tiempo de uniformización térmica de una barra aislada.
*Autor:* [Valdez Joel]

## Estructura del repositorio
El proyecto esta organizado de la siguiente forma para poder facilitar la navegación:
apendices
codigo
  toma_datos.py
  main.py
  parameters.py
  solve.py
  graphisc.py
  animation.py
datos
imágenes y animaciones
informe
resultados

## Requisitos
Para poder ejecutar la simulación y reproducir los resultados necesitas:
**Lenguaje:** Python3 o superior
**Librerías necesarias:** 'numpy'. 'matplotlib', 'time', 'Aqui va la de arduino'

## Ejecución de un caso base
Para correr la simulación estándar utilizando los datos experimentales de entrada:
1. Ubicarse en la carpeta de codigos:
2. Ejecuta el script principal indicando el archivo de datos en el script solve.py

## Archivos generados
Al terminar la ejecucion el programa creara automaticamente los siguientes archivos:

## Limitaciones conocidas
**Condiciones de contorno:** El modelo asume extremos aislados, temperatura constante, generación interna de calor y no contempla pérdidas por convección lateral.
**Rango de validez:** Los datos experimentales en .., fueron tomados bajo [ej: régimen estacionario / cargas menores a X], por lo que extrapolar fuera de este rango puede generar inestabilidad numérica.
