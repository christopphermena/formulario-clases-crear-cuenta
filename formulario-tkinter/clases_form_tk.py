diccionarioCuenta = {}
diccionarioUsuario = {}
diccionarioTerminos = {}
diccionarioOfertas = {}

class Usuario():

    #Constructor
    def __init__(self, nombre: str, apellido: str, rut: str, telefono: str, email: str,
                 recibe_promociones: bool, acepta_terminos: bool):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__rut = rut
        self.__telefono = telefono
        self.__email = email
        self.__recibe_promociones = recibe_promociones
        self.__acepta_terminos = acepta_terminos

    # --- Métodos públicos requeridos ---
    def ValidarCampos(self):
        #Valida que no hayan datos vacíos
        if self.__nombre == "":
            return False
        elif self.__apellido == "":
            return False
        elif self.__rut == "":
            return False
        elif self.__telefono == "":
            return False
        elif self.__email == "":
            return False
        elif self.__acepta_terminos is False:
            return False
        else:
            return True

    def RegistrarUsuario(self):

        global diccionarioUsuario

        #Registra al usuario en un diccionario
        diccionarioUsuario = {
            "nombre": self.__nombre,
            "apellido": self.__apellido,
            "rut": self.__rut,
            "telefono": self.__telefono,
            "email": self.__email,
            "recibe_promociones": self.__recibe_promociones,
            "acepta_terminos": self.__acepta_terminos
        }

        print(f"dicionario usuario : {diccionarioUsuario}")
        
        print("Usuario se ha registrado correctamente")


class Cuenta():

    #Constructor
    def __init__(self, username: str, password: str, estado: str, 
                 nombre: str, apellido: str, rut: str, telefono: str, 
                 email: str, recibe_promociones: bool, acepta_terminos: bool):
        
        # Atributos privados de Cuenta
        self.__username = username
        self.__password = password
        self.__estado = estado

        #Composición de la clase Usuario()
        #Aquí recién creo el objeto usuario
        self.__objetoUsuario = Usuario(nombre, apellido, rut, telefono, email, recibe_promociones, acepta_terminos)

    #Método getter para acceder al atributo privado __username
    def get_username(self):
        return self.__username
    
    #Método público requerido
    def RegistrarCuenta(self):

        global diccionarioCuenta

        """
        Regla de negocio:
        - No se registra la cuenta si NO acepta términos.
        - Al crear la cuenta, se registra el usuario.
        """
        if self.__objetoUsuario.ValidarCampos() == False:
            print("No se puede crear la cuenta, falta completar datos en el formulario o falta aceptar los términos y condiciones")
            return False

        #Asociación entre Cuenta() y TerminosyCondiciones()
        objetoTerminos = Terminos_Condiciones("Terminos y Condiciones", "Políticias y Privacidad", "30/10/2025", self)
        objetoTerminos.AceptarTerminos_Condiciones()
        
        self.__objetoUsuario.RegistrarUsuario()

        #Dependencia entre Cuenta() y OfertasyPromociones()
        Promociones_Ofertas("ofertas","promociones").EnviarOfertas()
 

        #Registrar la cuenta (incluye referencia al usuario)
        diccionarioCuenta = {
            "username": self.__username,
            "password": self.__password,   
            "estado": self.__estado     
        }
        
        print("Cuenta creada correctamente.")

        return True , {"usuario":diccionarioUsuario,
                       "cuenta":diccionarioCuenta,
                       "terminos":diccionarioTerminos,
                       "ofertas":diccionarioOfertas}

class Terminos_Condiciones():

    #Constructor
    def __init__(self,terminosyCondiciones: str, politicasPrivacidad: str,fechaContrato: str, cuenta:Cuenta):
        self.__terminosyCondiciones = terminosyCondiciones
        self.__politicasPrivacidad = politicasPrivacidad
        self.__fechaContrato = fechaContrato

        #Asociación con la clase Cuenta
        self.__cuenta=cuenta

    def AceptarTerminos_Condiciones(self):
        global diccionarioTerminos

        diccionarioTerminos = {"Términos y Condiciones":self.__terminosyCondiciones,
                               "Políticas y Privacidad":self.__politicasPrivacidad,
                               "Fecha de Contrato":self.__fechaContrato,
                                "Cuenta Asociada": self.__cuenta.get_username()}
              
        print(f"Términos y Condiciones Registrados por {diccionarioTerminos['Cuenta Asociada']}")

class Promociones_Ofertas():

    #Constructor
    def __init__(self,ofertas: str,promociones: str):
        self.__ofertas = ofertas
        self.__promociones = promociones

    def EnviarOfertas(self):
        global diccionarioOfertas

        diccionarioOfertas={"Ofertas": self.__ofertas,
                            "Promociones": self.__promociones}
        
        print(f"Estas son las ofertas {diccionarioOfertas['Ofertas']} y las promociones {diccionarioOfertas['Promociones']}")
    

