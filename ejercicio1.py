import random
import math


#Entradas
vfinal = int(input("Ingrese la velocidad final: "))
aceleracion =  int(input("Ingrese la aceleracion: "))
distancia =random.randint(1, 100) 


#Proceso 
vinicial =  math.sqrt(vfinal**2 - 2*aceleracion*distancia)

#Salida o Mostrar o Sacar o Visualizar o 
print(f"La velocidad inicia es: {vinicial}")
        

