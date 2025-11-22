from clases import Cuenta

def main():
    print("--- Crear Cuenta Jumbo ---\n")

    #Datos del formulario
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    rut= input("Rut: ")
    telefono = input("Teléfono: ")
    email = input("Email: ")
    recibePromociones = input("¿Desea recibir promociones? [s/n]: ").lower()
    aceptaTerminos = input("¿Acepta Términos y Condiciones? [s/n]: ").lower()

    if recibePromociones == "s":
        recibePromociones = True
    else:
        recibePromociones = False

    if aceptaTerminos == "s":
        aceptaTerminos = True
    else:
        aceptaTerminos = False


    #Datos de la cuenta
    username = input("Username: ")
    password = input("Password: ")
    estado = "Activa" 

    # Crear la cuenta (que compone al Usuario)
    objetoCuenta = Cuenta(username, password, estado, nombre, apellido, rut, telefono, email, recibePromociones, aceptaTerminos)

    registroCuenta, datosDiccionarios = objetoCuenta.RegistrarCuenta()

    if registroCuenta:

        print("\n--- Resultados ---")

        print("\n** Datos de Usuario Registrado: **")
        for llave, valor in datosDiccionarios["usuario"].items():
            print(f"  {llave}: {valor}")
            
        print("\n** Datos de la Cuenta Registrada: **")
        for llave, valor in datosDiccionarios["cuenta"].items():
            print(f"  {llave}: {valor}")

        print("\n** Términos y Condiciones: **")
        for llave, valor in datosDiccionarios["terminos"].items():
            print(f"  {llave}: {valor}")

        print("\n** Ofertas y Promociones: **")
        for llave, valor in datosDiccionarios["ofertas"].items():
            print(f"  {llave}: {valor}")
    
    else:
        print("No se ha podido registrar la cuenta...inténtelo nuevamente")


if __name__ == "__main__":
    main()
