import numpy as np

#######=======ARCHIVO=======#######
#lectura de las medidas
Archivo = "Datos_2.txt"
with open(Archivo, "r") as prueb2:
    contenido2 = prueb2.readlines()

#Extraccion de los datos
def Datos(contenido):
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
        T_DHT11.append(float(partes[2]))
        H_DHT11.append(float(partes[3]))
        T_N1.append(float(partes[4]))
        T_N2.append(float(partes[5]))
        T_N3.append(float(partes[6]))
        T_N4.append(float(partes[7]))
        T_N5.append(float(partes[8]))
        T_N6.append(float(partes[9]))
        resultados.append((float(partes[4]),float(partes[5]),float(partes[6]),float(partes[7]),float(partes[8]),float(partes[9])))
    Resul = np.array(resultados) + 273.15   #pasamos de °C a K
    return Resul, tiempo, T_DHT11

#Temoeraturas_Iniciales
def T_i(Temperatura_nodos):
    Tii = np.array(Temperatura_nodos[0])
    return Tii

#######DIFERENCIAS_FINITAS_EXPLICITA#######
def diferencias_finitas(Temp_i, deltat, alpha, deltax):
    T_nueva = Temp_i.copy()
    r = alpha * deltat / deltax**2
    # Nodo 1: extremo izquierdo
    T_nueva[0] = Temp_i[0] + 2*r*(Temp_i[1] - Temp_i[0])
    # Nodos interiores
    for i in range(1, len(Temp_i)-1):
        T_nueva[i] = Temp_i[i] + r*(Temp_i[i+1] - 2*Temp_i[i] + Temp_i[i-1])
    # Nodo 6: extremo derecho
    T_nueva[-1] = Temp_i[-1] + 2*r*(Temp_i[-2] - Temp_i[-1])
    return T_nueva

#######=======ESTABILIDAD=======#######
def encontrar_estables(T, deltat, umbral):
    T = np.asarray(T)
    n_filas = len(T)
    tiempo = np.linspace(0, (len(T) - 1) * deltat, n_filas)

    for idx, fila in enumerate(T):
        max = np.max(fila)
        min = np.min(fila)
        det = np.abs(max - min)

        if det < umbral:
            t_actual = tiempo[idx]
            print(f"Estable en t = {t_actual} (diferencia = {det:.6f})")
            return t_actual
    return None

#######=======TEMPERATURA_MEDIA=======#######
def T_PN(T):
    Promedio = []
    for i in T:
        TP = (0.5*i[0] + np.sum(i[1:-1]) + 0.5*i[-1]) / (len(i)-1)
        Promedio.append(float(TP))
    return Promedio

#######=======GUARDADO_DE_LOS_DATOS=======#######
def guardar(resultados, Tiempo, Temp_amb, deltat, N):
    tiem = np.arange(0, len(Tiempo) * deltat, deltat)
    with open("Resultados_simulacion.txt", "w") as archi:
        archi.write("Tiempo\tTemp_Amb\tnodo1\tnodo2\tnodo3\tnodo4\tnodo5\tnodo6\n")
        for i in range(len(Tiempo)):
            archi.write(f"{tiem[i]}\t{Temp_amb[i]}\t{resultados[i,0]}\t{resultados[i,1]}\t{resultados[i,2]}\t{resultados[i,3]}\t{resultados[i,4]}\t{resultados[i,5]}\n")
    return "Archivo guardado como Resultados_simulacion.txt (misma carpeta donde se encuentra el script)"

#######=======ESTIMACION_DE_GAMMA=======#######

def determinar_gamma(datos, tiempo, deltat, Tamb):
    tiempo = np.arange(0, len(tiempo) * deltat, deltat)
    pesos = np.array([0.5, 1, 1, 1, 1, 0.5])
    # Temperatura media espacial experimental
    T_media = np.sum(datos * pesos, axis=1) / 5
    gammas = []
    for n in range(len(T_media)-1):
        dt = tiempo[n+1] - tiempo[n]
        # Diferencia temporal de la temperatura media
        dT_dt = (T_media[n+1] - T_media[n]) / dt
        # Gamma obtenido en ese intervalo
        if abs(T_media[n] - Tamb) > 1e-6:
            gamma_n = -dT_dt / (T_media[n] - Tamb)
            gammas.append(gamma_n)
    gamma_estimado = np.mean(gammas)
    return gamma_estimado

#######=======SIMULACION_CON_EL_GAMMA=======#######
def diferencias_finitas_g(Temp_i, deltat, alpha, deltax, gamma, T_amb):
    T_nueva = Temp_i.copy()
    r = alpha * deltat / deltax**2
    # Nodo 1: extremo izquierdo
    T_nueva[0] = (Temp_i[0] + 2 * r * (Temp_i[1] - Temp_i[0]) - gamma * deltat * (Temp_i[0] - T_amb))
    # Nodos interiores
    for i in range(1, len(Temp_i)-1):
        T_nueva[i] = (Temp_i[i] + r * (Temp_i[i + 1] - 2 * Temp_i[i] + Temp_i[i - 1]) - gamma * deltat * (Temp_i[i] - T_amb))
    # Nodo 6: extremo derecho
    T_nueva[-1] = (Temp_i[-1] + 2 * r * (Temp_i[-2] - Temp_i[-1]) - gamma * deltat * (Temp_i[-1] - T_amb))
    return T_nueva
