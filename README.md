# Laboratorio_II-Trabajo_final
Trabajo final de la materia Laboratorio II de la Facultad de Cs. Exactas de la Universidad Nacional de Salta. Trabajo sobre el tiempo de uniformización de una barra aislada
# Tiempo de uniformización térmica de una barra aislada.
*Autor:* Valdez Joel

## Estructura del repositorio
El proyecto esta organizado de la siguiente forma para poder facilitar la navegación:
```text
Trabajo_Final
├── apendice/              #deducciones de algunas formulas/metodos ocupadas
├── armado_experimental/   #fotos del proceso de armado
├── codigos/                #codigos utilizados
│   ├── toma_datos.py
│   ├── toma_datos.ino     #codigo para el Arduino
│   ├── main.py
│   ├── parameters.py
│   ├── solve.py
│   ├── graphics.py
│   └── animation.py
├── datos/
│   ├── Datos_1.txt        #mediciones numero 1
│   ├── Datos_2.txt        #mediciones numero 2
│   └── Datos_3.txt        #mediciones numero 3
├── resultados/            #resultados obtenidos de la simulación.
└── informe/               #informe del trabajo con el nombre: 'Trabajo_Final.pdf' 
```

## Requisitos
Para poder realizar la toma de datos, ejecutar la simulación y reproducir los resultados necesitas:
* **Arduino Uno**
* **Materiales:** Protoboard, led, resistencia, cables macho-macho/hembra-hembra, 6 LM35, DHT11.
* **Lenguaje:** Python3 o superior
* **Librerías necesarias:** en Python: 'numpy'. 'matplotlib', 'time', en Arduino: 'DHT.h'

## Ejecución de un caso base
Para correr la simulación estándar utilizando los datos experimentales de entrada:
1. Ubicarse en la carpeta de codigos.
2. En el script solve.py, asignar a la variable 'Archivo' el nombre del archivo .txt (Datos_2.txt, que se encuentra en la carpeta "datos"), asegurarse que tenga la siguiente estructura:
* Hora | medida | Temp_amb | Humedad | nodo1 | nodo2 | nodo3 | nodo4 | nodo5 | nodo6
3. Ejecuta el script main.py

## Archivos generados
Al terminar la ejecucion el programa creara automaticamente los siguientes archivos:
* 'Resultados_simulacion.txt': Datos numéricos de la evolución térmica
* 'convergencia_tiempo.gif':  Animación de las temperaturas medidas
* 'simulacion_nodos.gif': Animación de las temperatura de los nodos
* 'Temp_media_experimental.png': Temperatura media experimental
* 'Temp_media_simulada.png': Temperatura media simulada
* 'Temp_media_experimental_con_gamma.png': Comparación entre la temperatura media y la simulada con el factor de perdidas
* 'Temp_nodos.png': Temperatura de los nodos experimental
* 'Temp_nodos_simula.png': Temperatura de los nodos simulada
* 'Tempvstiem_simulada.png': Temperatura en función del tiempo simulada
* 'Tempvstiem_xnodo.png': Temperatura de cada nodo por separado, experimental
* 'Tempvstiem_xnodosimula.png': Temperatura de cada nodo por separado, simulada
* 'Temvstiem.png': Temperatura en función del tiempo experimental

## Limitaciones conocidas
* **Condiciones de contorno:** El modelo asume extremos aislados, temperatura constante, generación interna de calor y no contempla pérdidas por convección lateral.
* **Rango de validez:** Los datos experimentales fueron tomados bajo régimen estable, por lo que extrapolar fuera de este rango puede generar inestabilidad numérica.
