#usando solo ciclos, condicionales, match case, realizar aplicativo que presente 5 eventos y establezca los datos necesarios a cada uno, la venta de tiquetes se debe hacer hasta cuando presione si
contador_boletos = 0
contador_precio = 0
precio_blessed = 50000
precio_badbunny = 70000
precio_shakira = 80000
precio_karolg = 60000
precio_jbalvin = 65000
print ("Bienvenido al sistema de venta de tiquetes")
print ("desea comprar un tiquete? (si/no)")
respuesta = input().lower()
while respuesta == "si":
    print("Eventos disponibles:")
    print("1. Concierto de Blessed")
    print("2. Concierto de Bad Bunny")
    print("3. Concierto de Shakira")
    print("4. Concierto de Karol G")
    print("5. Concierto de J Balvin")
    evento = int(input("Seleccione el número del evento al que desea asistir: "))
    match evento:
        case 1:
            print("Ha seleccionado el Concierto de Blessed.")
            nombre = input("Ingrese su nombre completo: ")
            documento = input("Ingrese su número de documento: ")
            cantidad = int(input("Ingrese la cantidad de tiquetes que desea comprar: "))
            email = input("Ingrese su correo electrónico: ")
            pais = input("Ingrese su país de residencia: ")
            departamento = input("Ingrese su departamento: ")
            ciudad = input("Ingrese su ciudad: ")
            precio = precio_blessed * cantidad
            direccion = input("Ingrese su dirección: ")
            print("Tiquetes comprados para", nombre, "Cantidad:", cantidad)
            print("Total a pagar: $", precio)
        case 2:
            print("Ha seleccionado el Concierto de Bad Bunny.")
            nombre = input("Ingrese su nombre completo: ")
            cantidad = int(input("Ingrese la cantidad de tiquetes que desea comprar: "))
            documento = input("Ingrese su número de documento: ")
            email = input("Ingrese su correo electrónico: ")
            pais = input("Ingrese su país de residencia: ")
            departamento = input("Ingrese su departamento: ")
            ciudad = input("Ingrese su ciudad: ")
            direccion = input("Ingrese su dirección: ")
            precio = precio_badbunny * cantidad
            print("Tiquetes comprados para", nombre, "Cantidad:", cantidad)
            print("Total a pagar: $", precio)
        case 3:
            print("Ha seleccionado el Concierto de Shakira.")
            nombre = input("Ingrese su nombre completo: ")
            cantidad = int(input("Ingrese la cantidad de tiquetes que desea comprar: "))
            documento = input("Ingrese su número de documento: ")
            email = input("Ingrese su correo electrónico: ")
            pais = input("Ingrese su país de residencia: ")
            departamento = input("Ingrese su departamento: ")
            ciudad = input("Ingrese su ciudad: ")
            direccion = input("Ingrese su dirección: ")
            precio = precio_shakira * cantidad
            print("Tiquetes comprados para", nombre, "Cantidad:", cantidad)
            print("Total a pagar: $", precio)
        case 4:
            print("Ha seleccionado el Concierto de Karol G.")
            nombre = input("Ingrese su nombre completo: ")
            cantidad = int(input("Ingrese la cantidad de tiquetes que desea comprar: "))
            documento = input("Ingrese su número de documento: ")
            email = input("Ingrese su correo electrónico: ")
            pais = input("Ingrese su país de residencia: ")
            departamento = input("Ingrese su departamento: ")
            ciudad = input("Ingrese su ciudad: ")
            direccion = input("Ingrese su dirección: ")
            precio = precio_karolg * cantidad
            print("Tiquetes comprados para", nombre, "Cantidad:", cantidad)
            print("Total a pagar: $", precio)
        case 5:
            print("Ha seleccionado el Concierto de J Balvin.")
            nombre = input("Ingrese su nombre completo: ")
            cantidad = int(input("Ingrese la cantidad de tiquetes que desea comprar: "))
            documento = input("Ingrese su número de documento: ")
            email = input("Ingrese su correo electrónico: ")
            pais = input("Ingrese su país de residencia: ")
            departamento = input("Ingrese su departamento: ")
            ciudad = input("Ingrese su ciudad: ")
            direccion = input("Ingrese su dirección: ")
            precio = precio_jbalvin * cantidad
            print("Tiquetes comprados para", nombre, "Cantidad:", cantidad)
            print("Total a pagar: $", precio)
        case _:
            print("Opción no válida. Por favor seleccione un evento válido.")
            print("desea comprar un tiquete? (si/no)")
            respuesta = input().lower()
    contador_boletos += cantidad
    contador_precio += precio
    print("desea comprar otro tiquete? (si/no)")
    respuesta = input().lower()
print("Ha comprado un total de", contador_boletos, "tiquetes.")
print("El total a pagar es: $", contador_precio)
print("Procediendo al pago...")
metodo_pago = input("Seleccione el método de pago (tarjeta/efecty): ").lower()
if metodo_pago == "tarjeta":
    numero_tarjeta = input("Ingrese el número de su tarjeta: ")
    fecha_vencimiento = input("Ingrese la fecha de vencimiento (MM/AA): ")
    cvv = input("Ingrese el CVV: ")
    print("Pago realizado con tarjeta")
elif metodo_pago == "efecty":
    print("Pago realizado en efecty")
else:
    print("Método de pago no reconocido.")
print("Procesando su compra...")
print("Compra realizada con éxito, su tiquete será enviado a su correo electrónico.")
print("Gracias por usar el sistema de venta de tiquetes.")

