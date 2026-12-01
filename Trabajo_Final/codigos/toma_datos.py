#######=======Trabajo_Final_Laboratorio_II=======#######
#######=======Programa_para_la_toma_de_datos=======#######
import time
import serial

#Conectar el programa con el arduino
def abrir_serial(puerto):
	ser = serial.Serial(puerto, 115200, timeout=2)
	time.sleep(2)
	return ser

#Cerrar la conexion del programa con el arduino
def cerrar_serial(ser):
	ser.close()

#Enviar una orden al arduino
def escribir_serial(ser, datos_envio):
	ser.write(datos_envio.encode())

#Recibir una respuesta del Arduino
def leer_serial(ser):
	linea = ser.readline().decode("utf-8", errors="replace").strip()
	return linea

#Guardar los datos
def datos(nombre_archivo, medida, T_DHT11, H_DHT11, LM1, LM2, LM3, LM4, LM5, LM6):
	fecha_hora = time.strftime("%H:%M:%S")			#%Y-%m-%d Fecha
	with open(nombre_archivo, "a") as archi:
		archi.write(f"{fecha_hora}\t{medida}\t{T_DHT11}\t{H_DHT11}\t{LM1}\t{LM2}\t{LM3}\t{LM4}\t{LM5}\t{LM6}\n")
		archi.flush()		#asegura que el dato se escriba fisicamente en el disco al instante


#######=======Programa=======#######
puerto_Ard = "COM6"
archivo = "Datos_medidos.txt"
with open(archivo, "a") as archiv:
	archiv.write("Hora\tMedida\tTemp_DHT\tHum_DHT\tnodo1\tnodo2\tnodo3\tnodo4\tnodo5\tnodo6\n")
Duracion = 32							#Minutos
tiempo_medidas = Duracion * 60			#segundos
ser = abrir_serial(puerto_Ard)
contador = []
temperaturas_dht = []
humedades_dht = []
tiempo_I = time.time()
tiempo_F = tiempo_I + tiempo_medidas
muestra = 0

while time.time() < tiempo_F:
	valores = []
	while len(valores) < 8 and time.time() < tiempo_F:
		linea = leer_serial(ser)
		if linea:
			valor = float(linea)
			valores.append(valor)
	# Solo guarda si se completaron los 8 valores antes de que se cumpla el tiempo
	if len(valores) == 8:
		muestra += 1
		T_DHT11 = valores[0]
		H_DHT11 = valores[1]
		LM1 = valores[2]
		LM2 = valores[3]
		LM3 = valores[4]
		LM4 = valores[5]
		LM5 = valores[6]
		LM6 = valores[7]
		hor = time.strftime("%H:%M:%S")
		datos(archivo, muestra, T_DHT11, H_DHT11, LM1, LM2, LM3, LM4, LM5, LM6)
		restante_seg = max(0, int(tiempo_F - time.time()))
		print(f"Medida {muestra}: T = {T_DHT11}, H = {H_DHT11}, LM1 = {LM1}, LM2 = {LM2}, LM3 = {LM3}, LM4 = {LM4}, LM5 = {LM5}, LM6 = {LM6}")
		print(f"HORA: {hor}")
		print(f"Tiempo_restante: {restante_seg}s")
		contador.append(len(temperaturas_dht) + 1)
		temperaturas_dht.append(T_DHT11)
		humedades_dht.append(H_DHT11)
#cerrar serie
cerrar_serial(ser)