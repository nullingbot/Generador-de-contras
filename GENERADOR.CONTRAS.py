#ERIK VILLAMARIN#
import random
#complejidad de generador de contras#
caracteres_permitidos = "a@bcd@efghijklm4n1op#qrstu#vwxy#zABC#DE@FGH#IJ1KL4MN6@!!!OP6QRS7!257TUVWXYZ0123456789!@#$"

while True:
    print("\n[GENERADOR DE CONTRASEÑAS]")
    print("[1. Generar contraseña]")
    print("[2. Salir]")
    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        longitud = int(input("Ingrese la longitud de la contraseña: "))
        contraseña = ""

        if longitud > 0:
            for i in range(longitud):
                caracter_al_azar = random.choice(caracteres_permitidos)
                contraseña = contraseña + caracter_al_azar
            print("Tu contraseña segura es:", contraseña)
        else:
            print("Error: La longitud debe ser mayor a 0.")

    elif opcion == "2":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida. Intente de nuevo.")