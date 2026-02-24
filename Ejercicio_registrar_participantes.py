#PROGRAMA DESARROLLADO POR : HABITH - NELSON - RICARDO

# Paso 1 : Se ingresa el numero de personas a registrar
numero_personas = int(input("Cuantas personas desea regitrar?: "))


#Paso 2: Se piden los datos de cada participantes
for i in range (numero_personas):
    nombre_a = input("Ingrese nombre de la persona: ")
    edad_a = int(input("Ingrese edad de la persona: "))

#----------------------------------------------------------------------------------------------

    # Si la edad es negativa, ingresar edad correcta, de lo contrario el sistema insistirá
    while edad_a < 0:
        edad_a = int((input("Error, ingrese un valor positivo: ")))
    conocimientos_a = input("Tiene conocimientos basicos de programacion? si/no: ")

#-------------------------------------------------------------------------------------------------

    #Validacion si cumple o no con los requisitos
    if edad_a > 15 and conocimientos_a == "si":
        print("Puede participar en el taller")

    else:
        print("No cumple con todos los requisitos")

print("Proceso finalizado")

print("hola mundo")