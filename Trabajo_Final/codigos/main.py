import numpy as np
import parameters as p
import solve as sol
import graphics as g
import animation as anim

#######=======DATOS_DEL_EXPERIMENTO=======#######
Temp_nodos2, Tiempo2, Temp_DHT2 = sol.Datos(sol.contenido2)
T_i2 = sol.T_i(Temp_nodos2)

#######=======DIFERENCIAS_FINITAS=======#######
t_f = (len(Tiempo2) -1) * p.deltat
N_pasos = int(t_f / p.deltat)
tiempo_simulado = np.linspace(0,t_f,N_pasos + 1)

#matriz de temperatura
evolucion = np.zeros((N_pasos + 1, p.N))

# Condición inicial
evolucion[0, :] = T_i2

# Integración temporal explícita
for n in range(N_pasos):
    evolucion[n+1, :] = sol.diferencias_finitas(evolucion[n, :], p.deltat, p.alpha, p.deltax)

#######=======GRAFICAS=======#######
#######Experimental#######
##Evolucion de la temperatura a lo largo del tiempo
g.Tempvstiem(sol.contenido2, p.deltat)
##Temperatura de cada sensor en cada instante de tiempo
g.Tempnodos(sol.contenido2)

#######Simulacion#######
##Evolucion de la temperatura a lo largo del tiempo - simulacion
g.Tevsti(evolucion, Tiempo2, p.N, p.deltat)
##Temperatura de cada sensor en cada instante de tiempo - simulacion
g.Tem_nodos(evolucion, Tiempo2, p.N, p.deltat)

#######=======GUARDAR_DATOS_OBTENIDOS=======#######
print(sol.guardar(evolucion, Tiempo2, Temp_DHT2, p.deltat, p.N))

#######=======TEMPERATURA_MEDIA=======#######
#Experimental
promedio = sol.T_PN(Temp_nodos2)
g.TeMe(promedio, Tiempo2, p.deltat)

#Simulacion
promedio_s = sol.T_PN(evolucion)
g.TeM(promedio_s, Tiempo2, p.deltat)

#Evolucion de la temperatura de cada nodo
g.TvstM(sol.contenido2, p.deltat)
g.Ttnodo(evolucion, Tiempo2, p.N, p.deltat)

#######=======ESTABILIDAD=======#######
print(sol.encontrar_estables(Temp_nodos2, p.deltat, p.tol))
print(sol.encontrar_estables(evolucion, p.deltat, p.tol))

#######=======GAMMA=======#######
T_amb = round(np.sum(Temp_DHT2) / len(Tiempo2), 2) + 273.15
gamma_s = sol.determinar_gamma(Temp_nodos2, Tiempo2, p.deltat, T_amb)
print("Gamma estimado:", gamma_s, "1/s")

#matriz de temperatura
evolucion_g = np.zeros((N_pasos + 1, p.N))
# Condición inicial
evolucion_g[0, :] = T_i2
# Integración temporal explícita
for n in range(N_pasos):
    evolucion_g[n+1, :] = sol.diferencias_finitas_g(evolucion_g[n, :], p.deltat, p.alpha, p.deltax, gamma_s, T_amb)

#######=======GRAFICA_COMPARATIVA_DE_TEMP_MEDIAS=======#######
promedio_s_g = sol.T_PN(evolucion_g)
g.TeM_g(promedio, promedio_s_g, Tiempo2, p.deltat)

#######=======ANIMACIONES=======#######
anim.generar_gif_convergencia()

anim.generar_gif_perfil_nodos()
