import numpy as np
import matplotlib.pyplot as plt
import parameters as p

#######=======EXPERIMENTO=======#######
#Temperatura en funcion del tiempo
def Tempvstiem(contenido, deltat):
    tiempo = []
    T_DHT11 = []
    H_DHT11 = []
    T_N1 = []
    T_N2 = []
    T_N3 = []
    T_N4 = []
    T_N5 = []
    T_N6 = []
    resultados = []

    for i in range(1, len(contenido)):
        partes = contenido[i].split()
        tiempo.append(partes[0])
        T_DHT11.append(float(partes[2]) + 273.15)
        H_DHT11.append(float(partes[3]))
        T_N1.append(float(partes[4]) + 273.15)
        T_N2.append(float(partes[5]) + 273.15)
        T_N3.append(float(partes[6]) + 273.15)
        T_N4.append(float(partes[7]) + 273.15)
        T_N5.append(float(partes[8]) + 273.15)
        T_N6.append(float(partes[9]) + 273.15)
        resultados.append((float(partes[4]),float(partes[5]),float(partes[6]),float(partes[7]),float(partes[8]),float(partes[9])))
    x = np.arange(0, len(tiempo) * deltat, deltat)

    plt.plot(x, T_DHT11, marker = "o", label="T_DHT11", linewidth=2)
    plt.plot(x, T_N1, marker = "o", label="Nodo 1")
    plt.plot(x, T_N2, marker = "o", label="Nodo 2")
    plt.plot(x, T_N3, marker = "o", label="Nodo 3")
    plt.plot(x, T_N4, marker = "o", label="Nodo 4")
    plt.plot(x, T_N5, marker = "o", label="Nodo 5")
    plt.plot(x, T_N6, marker = "o", label="Nodo 6")

    plt.title("Temperatura en funcion del tiempo - experimental")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Temperatura (K)")
    plt.legend()
    plt.grid()
    plt.tight_layout()
    plt.savefig("Temvstiem.png")
    plt.show()

#Respecto de cada nodo
def Tempnodos(contenido):
    tiempo = []
    T_DHT11 = []
    H_DHT11 = []
    T_N1 = []
    T_N2 = []
    T_N3 = []
    T_N4 = []
    T_N5 = []
    T_N6 = []
    resultados = []
    for i in range(1, len(contenido)):
        partes = contenido[i].split()
        tiempo.append(partes[0])
        T_DHT11.append(float(partes[2]) + 273.15)
        H_DHT11.append(float(partes[3]))
        T_N1.append(float(partes[4]) + 273.15)
        T_N2.append(float(partes[5]) + 273.15)
        T_N3.append(float(partes[6]) + 273.15)
        T_N4.append(float(partes[7]) + 273.15)
        T_N5.append(float(partes[8]) + 273.15)
        T_N6.append(float(partes[9]) + 273.15)
        resultados.append((float(partes[4]),float(partes[5]),float(partes[6]),float(partes[7]),float(partes[8]),float(partes[9])))
    Resul = np.array(resultados)  + 273.15
    x = np.arange(0, len(tiempo) * 20, 20)
    xs = np.arange(1, p.N+1)
    tiempos = np.linspace(0, len(tiempo)-1,7, dtype = int)

    for i in tiempos:
        plt.plot(xs, Resul[i], marker = "o", label = f"{x[i]}s")

    plt.title("Temperatura de los nodos - experimental")
    plt.xlabel("Nodos")
    plt.ylabel("Temperatura (K)")
    plt.grid()
    plt.legend()
    plt.savefig("Temp_nodos.png")
    plt.show()

#######=======SIMULACION=======#######
#Temperatura en funcion del tiempo
def Tevsti(T,t,N, deltat):
    ti = np.arange(0,len(t) * deltat, deltat)
    for g in range(N):
        plt.plot(ti, T[:, g], label = f"nodo{g+1}")
    plt.title("Temperatura en funcion del tiempo - simulada")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Temperatura (K)")
    plt.legend()
    plt.grid()
    plt.savefig("Tempvstiem_simula.png")
    plt.show()

#Respecto de cada nodo
def Tem_nodos(T,t,N,deltat):
    xs = np.arange(1, N+1)
    tiempos = np.linspace(0, len(t)-1,7, dtype = int)

    for g in tiempos:
        plt.plot(xs, T[g], marker = "^", label = f"t = {g*deltat}s")
    plt.title("Temperatura de los nodos - simulada")
    plt.xlabel("Nodos")
    plt.ylabel("Temperatura (K)")
    plt.grid()
    plt.legend()
    plt.savefig("Temp_nodos_simula.png")
    plt.show()

#######=======MEDIA=======#######
#experimental
def TeMe(Promedio, t, deltat):
    tiempos = np.arange(0, len(t)*deltat, deltat)
    plt.errorbar(tiempos, Promedio, yerr=1.5, fmt="o-", ecolor="grey", elinewidth=1.5, capsize=4, label = "Temperatura Media")
    plt.title(f"Temperatura Media experimental")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Temperatura (K)")
    plt.grid()
    plt.savefig(f"Temp_media_experimental.png")
    plt.show()
#simulada
def TeM(Promedio, t, deltat):
    tiempos = np.arange(0, len(t)*deltat, deltat)
    plt.plot(tiempos, Promedio, label="Temperatura Media")
    plt.title(f"Temperatura Media simulada")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Temperatura (K)")
    plt.grid()
    plt.savefig(f"Temp_media_simulada.png")
    plt.show()

#######=======EVOLUCION_TERMICA_DE_CADA_NODO_POR_SEPARADO=======#######
def TvstM(contenido, deltat):
    tiempo = []
    T_DHT11 = []
    H_DHT11 = []
    T_N1 = []
    T_N2 = []
    T_N3 = []
    T_N4 = []
    T_N5 = []
    T_N6 = []
    resultados = []
    for i in range(1, len(contenido)):
        partes = contenido[i].split()
        tiempo.append(partes[0])
        T_DHT11.append(float(partes[2]) + 273.15)
        H_DHT11.append(float(partes[3]))
        T_N1.append(float(partes[4]) + 273.15)
        T_N2.append(float(partes[5]) + 273.15)
        T_N3.append(float(partes[6]) + 273.15)
        T_N4.append(float(partes[7]) + 273.15)
        T_N5.append(float(partes[8]) + 273.15)
        T_N6.append(float(partes[9]) + 273.15)
        resultados.append((float(partes[4]),float(partes[5]),float(partes[6]),float(partes[7]),float(partes[8]),float(partes[9])))
    x = np.arange(0, len(tiempo) * deltat, deltat)
    N = 6
    plt.figure(figsize=(13, 7))
    lista = [T_N1, T_N2, T_N3, T_N4, T_N5, T_N6]
    colores = ["b", "r", "g", "c", "y", "m"]
    contador = 0
    for u in range(N):
        plt.subplot(3, 2, u+1)
        plt.plot(x, lista[u], c = colores[contador], label = f"nodo {u+1}")
        plt.xlabel("Tiempo (s)")
        plt.ylabel("Temperatura (K)")
        plt.legend()
        plt.grid()  #True, linestyle="--"
        contador += 1
    plt.suptitle("Temperaturas en funcion del tiempo de cada nodo - experimental")
    plt.tight_layout()
    plt.savefig("Tempvstiem_xnodo.png")
    plt.show()

def Ttnodo(T,t,N, deltat):
    plt.figure(figsize=(13,7))
    tiemp = np.arange(0, len(t)*deltat, deltat)
    colores = ["b", "r", "g", "c", "y", "m"]
    contador = 0
    for g in range(N):
        plt.subplot(3,2,g+1)
        plt.plot(tiemp, T[:, g], c = colores[contador], label = f"nodo{g+1}")
        plt.xlabel("Tiempo (s)")
        plt.ylabel("Temperatura (K)")
        plt.legend()
        plt.grid()
        contador += 1
    plt.suptitle("Temperatura en funcion del tiempo de cada nodo - simulada")
    plt.tight_layout()
    plt.savefig("Tempvstiem_xnodosimula.png")
    plt.show()
#Errror de instrumentacio +-0,5 a 1.5°c

#######=======TEMPERATURA_MEDIA_CON_GAMMA=======#######
def TeM_g(Promedio1, Promedio2, t, deltat):
    tiempos = np.arange(0, len(t)*deltat, deltat)
    plt.errorbar(tiempos, Promedio1, yerr=1.5, fmt="o-", ecolor="grey", elinewidth=1.5, capsize=4, label = "Experimental")
    plt.plot(tiempos, Promedio2, label = "Simulada con gamma")
    plt.title(f"Comparacion de temperaturas medias")
    plt.xlabel("Tiempo (s)")
    plt.ylabel("Temperatura (K)")
    plt.grid()
    plt.legend()
    plt.savefig(f"Temp_media_simulada_con_gamma.png")
    plt.show()
