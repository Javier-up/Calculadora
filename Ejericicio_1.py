"""
1.Esta es una calculadora con todas sus funciónes como sumar, resta, multiplicar, dividir.
2.Se hace una función para seleccionar que desea el usuario.
3.Las operaciones se logran por medio de if.

Realizado por Frederick Alvarado.
13/08/2025.
"""

import os
def Limpiar_consola():
    if os.name  == 'nt': 
        os.system('cls')

def DATOS(): #Se piden los datos solicitados
    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))
    return num1, num2
    
def SUMA(): #Se hace la operación de la suma
    print("SUMA")
    num1, num2 = DATOS()
    resultado = num1 + num2

def RESTA(): #Se hace la operación de la resta
    print("RESTA")
    num1, num2 = DATOS()
    resultado = num1 - num2

def MULTIPLICACIÓN(): #Se hace la operación de la multiplicación
    print("MULTIPLICACIÓN")
    num1, num2 = DATOS()
    resultado = num1 * num2

#Se muestra el resultado de las operaciones
    print(f"\nRESULTADO; {num1} + {num2} = {resultado}")
    print(f"\nRESULTADO; {num1} - {num2} = {resultado}")
    print(f"\nRESULTADO; {num1} * {num2} = {resultado}")

    input("Presione Enter para continuar...")

#Se hace una función para las opciónes pedidas por el usuario
    while True:
        Limpiar_consola()
        print("Seleccione una opción: ")
        print("1. SUMA")
        print("2. RESTA")
        print("3. MULTIPLICACIÓN")
        print("4. Salir")
        opción = input("Ingrese el número de la opción deseada: ")

#Operacion para sumar
        if opción == '1':
            SUMA()
#Operación para restar
        if opción == '2':
            RESTA()
#Operación para multiplicar
        if opción == '3':
            MULTIPLICACIÓN()
#Opción de salir y despedida
        elif opción == '5':
            print("\nSaliendo del sistema... ¡Hasta Luego!")
            break
        else:
            print("Opción no valida.")

        

