#paso 1: solicitar a el usuario que ingrese la edad del cliente

edad = int(input("Porfavor ingresa tu edad: "))

#paso 2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca


permitido = True if edad >= 18 else False #Ternario

#paso 3:  Mostrar al usuario si su cliente puede o  no ingresar a la discoteca

if permitido:
    print("¡El cliente puede ingresar a la discoteca!")
else:
    print("Lo sentimos mucho, no se puede ingresar a la dicoteca siendo menor de edad")