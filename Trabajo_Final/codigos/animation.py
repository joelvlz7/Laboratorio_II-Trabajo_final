import matplotlib.animation as animation
import matplotlib.pyplot as plt

#######=======ANIMACION_N1=======#######
def generar_gif_convergencia(nombre_archivo="Datos_2.txt",archivo_salida="convergencia_tiempo.gif", num_nodos=6, y_lim=(20, 105), fps=2.5,):
  # 1. Leer los datos desde el archivo .txt
  horas = []
  temp_dht = []
  series_nodos = [[] for _ in range(num_nodos)]
  with open(nombre_archivo, "r", encoding="utf-8") as archivo:
    next(archivo)  # Saltar encabezados
    for linea in archivo:
      linea = linea.strip()
      if not linea:
        continue
      columnas = linea.split()
      horas.append(columnas[0])
      temp_dht.append(float(columnas[2]))
      for i in range(num_nodos):
        series_nodos[i].append(float(columnas[4 + i]))
  # 2. Configurar el gráfico
  fig, ax = plt.subplots(figsize=(10, 5))
  colores = ["#e6194b", "#f58231", "#ffe119", "#3cb44b", "#42d4f4", "#4363d8"]
  lineas = []
  for i in range(num_nodos):
    # Usar módulo (%) en colores evita errores si num_nodos > 6
    (linea,) = ax.plot([], [], marker="o", markersize=4, linewidth=2, color=colores[i % len(colores)], label=f"Nodo {i+1}",)
    lineas.append(linea)
  (linea_amb,) = ax.plot([], [], linestyle="--", color="gray", linewidth=1.5, label="Temp. Ambiente (DHT)",)
  eje_x_indices = list(range(len(horas)))
  ax.set_xlim(0, len(horas) - 1)
  ax.set_ylim(y_lim[0], y_lim[1])
  ax.set_xticks(eje_x_indices)
  ax.set_xticklabels(horas, rotation=45, ha="right", fontsize=8)
  ax.set_xlabel("Tiempo (Hora)")
  ax.set_ylabel("Temperatura (°C)")
  ax.set_title("Evolución temporal y convergencia hacia la uniformidad")
  ax.grid(True, linestyle=":", alpha=0.6)
  ax.legend(loc="upper right", ncol=2)
  plt.tight_layout()

  # 3. Función interna (anidada) para animar cada cuadro
  def actualizar(frame):
    x_actual = eje_x_indices[: frame + 1]
    for i in range(num_nodos):
      lineas[i].set_data(x_actual, series_nodos[i][: frame + 1])
    linea_amb.set_data(x_actual, temp_dht[: frame + 1])
    return lineas + [linea_amb]

  # 4. Generar y guardar el GIF
  ani = animation.FuncAnimation(fig, actualizar, frames=len(horas), interval=400, blit=True)
  ani.save(archivo_salida, writer="pillow", fps=fps)
  plt.close(fig)  # Libera la memoria RAM al terminar el gráfico
  print(f"Archivo '{archivo_salida}' guardado.")

#######=======ANIMACION_N2=======#######
def generar_gif_perfil_nodos(nombre_archivo="Datos_2.txt", archivo_salida="simulacion_nodos.gif", num_nodos=6, y_lim=(20, 105), fps=2, intervalo_ms=500,):
  # 1. Leer y procesar los datos desde un archivo .txt
  registros = []
  with open(nombre_archivo, "r", encoding="utf-8") as archivo:
    next(archivo)  # Saltar encabezados
    for linea in archivo:
      linea = linea.strip()
      if not linea:
        continue
      columnas = linea.split()
      registros.append({"hora": columnas[0], "medida": columnas[1], "temp_dht": float(columnas[2]), "nodos": [float(valor) for valor in columnas[4 : 4 + num_nodos]],})

  # 2. Configurar el gráfico
  eje_x = list(range(1, num_nodos + 1))
  x_min, x_max = 0.8, num_nodos + 0.2
  fig, ax = plt.subplots(figsize=(8, 5))
  (linea_nodos,) = ax.plot([], [], marker="o", color="crimson", linewidth=2.5, markersize=8, label="Nodos",)
  (linea_amb,) = ax.plot([], [], linestyle="--", color="dodgerblue", label="Temp. Ambiente (DHT)",)
  ax.set_xlim(x_min, x_max)
  ax.set_ylim(y_lim[0], y_lim[1])
  ax.set_xticks(eje_x)
  ax.set_xlabel("Número de Nodo")
  ax.set_ylabel("Temperatura (°C)")
  ax.set_title("Convergencia de Temperatura en los Nodos")
  ax.grid(True, linestyle=":", alpha=0.6)
  texto_tiempo = ax.text(0.04, 0.90, "", transform=ax.transAxes, fontsize=11, fontweight="bold")
  ax.legend(loc="upper right")
  plt.tight_layout()

  # 3. Función interna de actualización por fotograma
  def actualizar(frame):
    dato = registros[frame]
    linea_nodos.set_data(eje_x, dato["nodos"])
    linea_amb.set_data([x_min, x_max], [dato["temp_dht"], dato["temp_dht"]])
    texto_tiempo.set_text(f"Hora: {dato['hora']}  |  Medida: {dato['medida']}")
    return linea_nodos, linea_amb, texto_tiempo

  # 4. Generar y guardar el archivo GIF
  ani = animation.FuncAnimation(fig, actualizar, frames=len(registros), interval=intervalo_ms, blit=True)
  ani.save(archivo_salida, writer="pillow", fps=fps)
  plt.close(fig)  # Libera la memoria RAM tras guardar
  print(f"Archivo '{archivo_salida}' guardado.")
