import tkinter as tk
from tkinter import messagebox
from clases_form_tk import Cuenta

def crear_formulario():
    root = tk.Tk()
    root.title("Formulario Jumbo -- Crear Cuenta")
    root.resizable(False,False)
    
    #Elementos del formulario
    nombre = tk.StringVar()
    apellido = tk.StringVar()
    rut = tk.StringVar()
    telefono = tk.StringVar()
    email = tk.StringVar()
    username = tk.StringVar()
    password = tk.StringVar()
    promociones = tk.BooleanVar(value=False)
    terminos = tk.BooleanVar(value=False)

    fila = 0
    tk.Label(root, text="Nombre").grid(row=fila, column=0, sticky="w", padx=10, pady=5)
    tk.Entry(root, textvariable=nombre, width=40).grid(row=fila, column=1, padx=10, pady=5)
    
    fila += 1
    tk.Label(root, text="Apellido").grid(row=fila, column=0, sticky="w", padx=10, pady=5)
    tk.Entry(root, textvariable=apellido, width=40).grid(row=fila, column=1, padx=10, pady=5)
    
    fila += 1
    tk.Label(root, text="Rut").grid(row=fila, column=0, sticky="w", padx=10, pady=5)
    tk.Entry(root, textvariable=rut, width=40).grid(row=fila, column=1, padx=10, pady=5)
    
    fila += 1
    tk.Label(root, text="Teléfono").grid(row=fila, column=0, sticky="w", padx=10, pady=5)
    tk.Entry(root, textvariable=telefono, width=40).grid(row=fila, column=1, padx=10, pady=5)
    
    fila += 1
    tk.Label(root, text="email").grid(row=fila, column=0, sticky="w", padx=10, pady=5)
    tk.Entry(root, textvariable=email, width=40).grid(row=fila, column=1, padx=10, pady=5)
    
    fila += 1
    tk.Checkbutton(
        root,
        text = "Acepto recibir informacion de ofertas y promociones",
        variable = promociones,
    ).grid(row=fila, column=0, columnspan=2, sticky="w", padx=10, pady=5)
    
    fila += 1
    tk.Checkbutton(
        root,
        text = "Acepto los terminos y condiciones de ofertas y promociones",
        variable = terminos,
    ).grid(row=fila, column=0, columnspan=2, sticky="w", padx=10, pady=5)
    
    fila += 1
    tk.Label(root, text="Username").grid(row=fila, column=0, sticky="w", padx=10, pady=5)
    tk.Entry(root, textvariable=username, width=40).grid(row=fila, column=1, padx=10, pady=5)
    
    fila += 1
    tk.Label(root, text="Password").grid(row=fila, column=0, sticky="w", padx=10, pady=5)
    tk.Entry(root, textvariable=password, width=40).grid(row=fila, column=1, padx=10, pady=5)
    
    #Accion del boton
    def on_crear_cuenta():
        nombre_entry = nombre.get().strip()
        apellido_entry = apellido.get().strip()
        rut_entry = rut.get().strip()
        telefono_entry = telefono.get().strip()
        email_entry = email.get().strip()
        username_entry = username.get().strip()
        password_entry = password.get().strip()
        recibe_promociones = promociones.get()
        acepta_terminos = terminos.get()
        estado = "Activa"
        
        objetoCuenta = Cuenta(username_entry, password_entry, nombre_entry, 
                              apellido_entry, rut_entry, telefono_entry, email_entry, 
                              recibe_promociones, acepta_terminos, estado)
        
        registro_ok, datos = objetoCuenta.RegistrarCuenta()
        
        if not registro_ok:
            messagebox.showerror(
                "Error",
                "No se ha podido registrar la cuenta.\n"
                "Revise que todos los campos esten completos y que acepte los terminos"
            )
            return
        
        resumen = []
        
        resumen.append("Datos del Usuario")
        for clave, valor in datos["usuario"].items():
            resumen.append(f"{clave}: {valor}")
            
        resumen.append("Datos de la Cuenta")
        for clave, valor in datos["cuenta"].items():
            resumen.append(f"{clave}: {valor}")
            
        resumen.append("Terminos y condiciones")
        for clave, valor in datos["terminos"].items():
            resumen.append(f"{clave}: {valor}")
            
        resumen.append("Ofertas y Promociones")
        for clave, valor in datos["ofertas"].items():
            resumen.append(f"{clave}: {valor}")
            
        messagebox.showinfo("Cuenta Creada", "\n".join(resumen))
                
    fila += 1
    tk.Button(root, text="Crear Cuenta", command=on_crear_cuenta).grid(row=fila, column=0, columnspan=2, pady=15)
    
    root.mainloop()
    
if __name__=="__main__":
    crear_formulario()