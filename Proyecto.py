import csv

lista_datos=[]

with open ("Nueva_base.csv", "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)
    lista_datos = list(lector)

#print(lista_datos[0])  # diccionario de listas

    consulta = print("Digite numero solicitud: ")
    consecutivo = int(input()) - 1
    print(lista_datos[consecutivo])

with open ("Nueva_base.csv", "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)

    for puntos in lector:
        print(puntos["PUNTAJE ICFES"])


    #puntaje1 = puntos
    #print(puntaje1)

# with open ("Nueva_base.csv", "r", encoding="utf-8-sig") as archivo:
#     lector = csv.DictReader(archivo)
    
#     for linea in lector:
#         print(linea["NOMBRE Y APELLIDO"].upper()) #cambio a mayuscula fija rf5

        
# cantidad_admitidos = sum(1 for n in puntaje1 if n > 65)
# print("El total de aspirantes admitidos es: ", cantidad_admitidos)

# cantidad_no_admitidos = sum(1 for n in puntaje1 if n < 65)
# print("El total de aspirantes no admitidos es: ", cantidad_no_admitidos)

# grupo_1 = 0
# grupo_2 = 0

# for puntaje in puntaje1:
#     if puntaje <= 65:
#          print("No admitido")
#     else:
#         print("admitido")


import csv

lista_datos=[]

with open ("Nueva_base.csv", "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)
    lista_datos = list(lector)

#print(lista_datos[0])  # diccionario de listas

    consulta = print("Digite su numero solicitud: ")  ## RF10 consulta interactiva
    consecutivo = int(input()) - 1
    print(lista_datos[consecutivo])

with open ("Nueva_base.csv", "r", encoding="utf-8-sig") as archivo:
    lector = csv.DictReader(archivo)

    puntajes_icfes = [int(fila["PUNTAJE ICFES"]) for fila in lector]
    
    print(puntajes_icfes)

#with open ("Nueva_base.csv", "r", encoding="utf-8-sig") as archivo:
#    lector = csv.DictReader(archivo)
    
#    for linea in lector:
#        print(linea["NOMBRE Y APELLIDO"].upper()) #cambio a mayuscula fija rf5
       
Admitidos = 0
No_admitidos = 0

for puntaje in puntajes_icfes:
    if puntaje <= 65:
        No_admitidos += 1
    else:
        Admitidos += 1

print("Total aspirantes admitidos: ", Admitidos)
print("Total aspirantes no admitidos: ", No_admitidos)

tasa_admitidos = Admitidos/len(puntajes_icfes)
print("Tasa de admitidos: ", tasa_admitidos*100)

tasa_no_admitidos = (No_admitidos/len(puntajes_icfes))
round(tasa_no_admitidos, 2)
print("Tasa de no admitidos: ",  tasa_no_admitidos*100)

from collections import Counter
import csv
from pathlib import Path
import statistics
import matplotlib.pyplot as plt

modas = statistics.multimode(puntajes_icfes)
mediana = statistics.median(puntajes_icfes)

print("Moda(s):", modas)
print("Mediana:", mediana)

#Categortias distintas mediante set:

categorias = set()

for fila in lista_datos:
    categorias.add(fila["FACULTAD"])

print("Facultades:", categorias)

#media

media = statistics.mean(puntajes_icfes)
print("Media:", media)

plt.bar(["Admitidos", "No admitidos"], [Admitidos, No_admitidos], color=["#2ecc71", "#e74c3c"])
plt.title("Aspirantes por estado")
plt.show()

total = len(lista_datos)
print("Conclusiones:")
print("-", round(Admitidos/total*100, 2), "% admitidos y", round(No_admitidos/total*100, 2), "% no admitidos")
print("- Media", round(media, 2), "y mediana", mediana, "estan cercanas")


#CONCLUSIONES

#Durante la realización del ejercicio podemos concluir lo siguiente:

#- Python es un lenguaje muy amigable que nos permite realizar desde ejercicios de manejos de datos pequeños, hasta automatizar grandes procesos del día como lo realizamos actualmente, en el cual por medio de una base de datos sencilla, buscamos la manera de modelar los datos, crear interfaces, realizar consultas.

#- Algunos conceptos de estadística principalmente inferencial, nos permitió trabajar con una base de datos, interpretando los  resultados y predecir posibles situaciones futuras, en nuestro caso conocemos el comportamiento de una población en una universidad por medio de la moda y la media. 

#- los resultados e impresiones que realizamos  respecto a los datos nos permite conocer ciertas tendencias antes de realziar el proceso de selección de los alumnos ya que actúa como un filtro.

#- Nuestro código nos permite realizar un proceso de preselección basado en los resultados obtenidos en las pruebas icfes, lo cual es importante ya que permite automatizar el proceso de selección.
