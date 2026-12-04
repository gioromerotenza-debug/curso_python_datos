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
