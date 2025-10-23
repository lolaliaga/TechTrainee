#Pre Entrega# 
#Consigna: Desarrollar un programa que cumpla con: 
# uno. ingreso de datos de productos almacenados en una lista, representado como una sublista de tres elementos o categorias. 
# dos.  El programa debe incluir una funcionalidad para mostrar en pantalla todos los productos ingresados. La información debe presentarse de manera ordenada y legible, con cada producto numerado. 
# tres. El sistema debe permitir buscar productos por su nombre. Si encuentra coincidencias, debe mostrar la información completa de los productos que coincidan. Si no hay coincidencias, debe informar que no se encontraron resultados. 
# cuatro. El sistema debe permitir eliminar un producto de la lista, identificándolo por su posición (número) en la lista. 

#Desarrollo#
#Sistema de Gestion de Tutores del Departamento de Calidad#



#Primero hice tres listas, después pasé cada tutor a una sublista#

#tutores_ID = [ 101, 102, 103, 104, 105, 106, 107, 108]
#print(f"Lista de Tutores por ID {tutores_ID}")

#tutores_Nombre_Apellido = ['Alejandra Molina', 'Andres Mendoza', 'Aron Ibañez', 'Diego Vasquez', 'Franco Barrionuevo', 'Lorenz Pulgar', 'Juan Solano', 'Alexandra Toro']
#print (f"Lista de Tutores por Nombre {tutores_Nombre_Apellido}")

#tutores_ID_Curso = [ 1212, 1189, 1210, 1209, 1106, 1215, 1627, 1643 ]
#print (f"Lista de Cursos(por ID) {tutores_ID_Curso}")

#Version Optimizada, una Lista con Sublistas# Despues lo pasare a Diccionarios

tutores = [
    [101, 'Alejandra Molina', 1212],
    [102, 'Andres Mendoza', 1189],
    [103, 'Aron Ibañez', 1210],
    [104, 'Diego Vasquez', 1209],
    [105, 'Franco Barrionuevo', 1106],
    [106, 'Lorenz Pulgar', 1215],
    [107, 'Juan Solano', 1627],
    [108, 'Alexandra Toro', 1643]
] 



# funcionamiento de cada item del Menu #  
            
#1
def agregar_tutor ():
    print("Ingresando a Opcion 1: Agregar tutor")
    ID_tutor = input("Número de ID: ").strip()
    if not ID_tutor.isdigit():
        print("ERROR: El ID debe ser numérico. Ingresa el ID:")
    elif len(ID_tutor) !=3:
        print("ERROR: El ID del curso debe tener tres digitos. Ingresa el ID del curso:") 
        return
    nombre_apellido = input("Ingresa el Nombre y el Apellido: ").strip().title()
    if nombre_apellido == "": 
        print("ERROR! No puedes dejar el espacio vacio")
        print("Comencemos de nuevo.")
        print("Por favor, Ingresa el Nombre y el Apellido del tutor a ingresar: ")
        return #vuelve al menu una vez que haga un bucle en el menu
    else:
        ID_curso_principal = input("ID del Curso con el que aprobo el Onboarding: ") #validacion por cantidad de caracteres
        if not ID_curso_principal.isdigit():
            print("ERROR: El ID debe ser numérico. Ingresa el ID:")
            return
        elif len(ID_curso_principal) !=4:
            print("ERROR: El ID del curso debe tener cuatro digitos. Ingresa el ID del curso:")
            return
        
        tutor = [ID_tutor, nombre_apellido, ID_curso_principal]
        tutores.append(tutor)
        print(f"Tutor Nro.{ID_tutor}, Nombre {nombre_apellido}, curso {ID_curso_principal} agregado correctamente.\n")
        return
#2
def mostrar_tutor ():
    print("\nIngresando a Opcion 2: Mostrando todos los tutores de Kodland segun (ID), (Nombre y Apellido), (Curso principal)")
    len_tutores = len(tutores)
    for index in range(len_tutores):
            print(f"Tutor {index}: {tutores[index]}") #como hacer para que comience la cuenta en uno 
    print(f"Cantidad de Tutores: {len(tutores)}")
    return
#3
def buscar_tutor (): #esto no funciona Fede :( )
    print("Ingresando a Opcion 3: Buscando tutor...primero exportare la lista...")
    len_tutores = len(tutores)
    for index in range(len_tutores):
        print(f"Tutor {index}: {tutores[index]}")

    busqueda = input("\nAhora si, ingresa Nombre y Apellido, o el ID del tutor:")
    resultado_tutor = []
    for tutor in tutores:
        if busqueda == str(tutor[0]) or busqueda in tutor[1]:
            resultado_tutor.append(tutores)
            print(f"Resultado de la busqueda:")
            for tutor in resultado_tutor:
                    print(f"ID: {t[0]}, Nombre: {t[1]}, Curso: {t[2]}") 
        else:
            print("No se encontraron tutores asociados a esos datos.")
            return
#4
def eliminar_tutor ():  #esto no funciona Fede :( )
    print("Ingresando a Opcion 4: Eliminar tutor. Identifique el numero de tutor que quiere eliminar.")  
    len_tutores = len(tutores)
    for index in range(len_tutores):
        print(f"Tutor {index}: {tutores[index]}")
    
    tutores.remove = (input("\nIngresa el nro de tutor a eliminar: "))
    print (tutores)
    print (len(tutores))
    return


#menu#
while True:
    print("------ Menú de Opciones / Gestión de Tutores ------")
    print("1. Mostrar el listado completo de Tutores")
    print("2. Agregar tutor")
    print("3. Buscar tutor")
    print("4. Eliminar tutor")
    print("5. Salir")

    opcion = input ("Selecciona una opcion: ")

    match opcion:
        case "1":
            mostrar_tutor ()
        case "2":
            agregar_tutor ()
        case "3":
            buscar_tutor ()
        case "4":
            eliminar_tutor () #aca agregar confirmacion de admin a futuro#
        case "5":
            print("Gracias por usar el Sistema de Gestion. Hasta la proxima!")
            break
        case _:
            print("Opción incorrecta. Intenta de nuevo.\n")
        


print(("------ Fin del programa ------")) 





