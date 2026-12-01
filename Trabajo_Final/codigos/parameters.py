#######Parametros_del_tubo#######
m = 0.0588      #[kg] masa
L = 0.403       #[m] longitud
D_e = 0.008     #[m] diametro exterior
D_i = 0.0065    #[m] diametro interior
rho = 8960      #[kg/m^3] densidad
Cp = 385        #[J/kgK] calor especifico
k = 400         #[W/mK] conductividad termica
alpha = 1.17e-4 #[m^2/s] difusividad termica


#######Distribucion_sensores#######
deltax = 0.08  #[m] distancia entre sensores a lo largo de la barra
N = 6          #cantidad de nodos
deltat = 20    #[s]

#######Parametros_para_los_calculos#######
gamma = k/(rho*Cp*deltax)
tol = 0.2      #°C