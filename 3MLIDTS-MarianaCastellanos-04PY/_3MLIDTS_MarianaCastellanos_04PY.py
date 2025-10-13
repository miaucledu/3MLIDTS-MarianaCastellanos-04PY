import tkinter as tk
from tkinter import messagebox

def limpiar_campos():
    txtNombre.delete(0,tk.END)
    txtApellidos.delete(0,tk.END)
    txtEdad.delete(0,tk.END)
    txtEstatura.delete(0,tk.END)
    txtTelefono.delete(0,tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()


def guardar_valores():

    nombres= txtNombre.get()
    apellidos = txtApellidos.get()
    edad= txtEdad.get()
    estatura= txtEstatura.get()
    telefono= txtTelefono.get()

    #Radiobuttons para genera
    genero = ""
    
    if var_genero.get()==1:
        genero= "Hombre"
    elif var_genero.get()==2:
        genero= "Mujer"

    # validar que los campos tengan el formato correcto
    if(es_entero_valido(edad)) and es_decimal_valido(estatura) and es_entero_valido_de_10_digitos(telefono) and es_texto_valido(nombres) and es_texto_valido(apellidos):
        ## Generar la cadena de caracteres
        datos = "Nombre: "+ nombres +"\n"+"Apellidos: "+ apellidos +"\n"+"Edad: "+ edad +" anos\n"+"Estatura: "+ estatura +"\n"+"Telefono: "+ telefono +"\n"+"Genero: " +genero
    
    #Cadena de caracteres
    datos = "Nombres: "+ nombres +"\n"+"Apellidos: "+ apellidos +"\n"+"Edad: "+ edad +"anos\n"+"Estatura: "+ estatura +"\n"+"Telefonos: "+ telefono 

    with open("042025Datos.txt", "a") as archivo:
        archivo.write( datos +"\n\n")

    messagebox.showinfo("Informacion", "Datos guardados con exito: \n\n" + datos)
    txtNombre.delete(0,tk.END)
    txtApellidos.delete(0,tk.END)
    txtEdad.delete(0,tk.END)
    txtEstatura.delete(0,tk.END)
    txtTelefono.delete(0,tk.END)
    var_genero.set(0)

def es_entero_valido(valor):
    try:
        int(valor)
        return True
    except ValueError:
        return False

def es_decimal_valido(valor):
    try:
        float(valor)
        return True
    except ValueError:
        return False

def es_entero_valido_de_10_digitos(valor):
    return valor.isdigit() and len(valor) == 10

def es_texto_valido(valor):
    return bool(re.match("^[a-zA-Z\s]+$"), valor)

ventana = tk.Tk()   
ventana.geometry("520x500")
ventana.title("Formulario Vr.01")
var_genero = tk.IntVar()

lblNombre = tk.Label(ventana, text="Nombres: ")
lblNombre.pack()
txtNombre = tk.Entry()
txtNombre.pack()
lblApellidos = tk.Label(ventana, text= "Apellidos: ")
lblApellidos.pack()
txtApellidos= tk.Entry()
txtApellidos.pack()
lblTelefono = tk.Label(ventana, text= "Telefono: ")
lblTelefono.pack()
txtTelefono = tk.Entry()
txtTelefono.pack()
lblEdad = tk.Label(ventana, text= "Edad: ")
lblEdad.pack()
txtEdad = tk.Entry()
txtEdad.pack()
lblEstatura = tk.Label(ventana, text= "Estatura")
lblEstatura.pack()
txtEstatura = tk.Entry()
txtEstatura.pack()
lblGenero = tk.Label(ventana, text= "Genero")
lblGenero.pack()
rdbHombre = tk.Radiobutton(ventana, text= "Hombre", variable = var_genero, value= 1)
rdbHombre.pack()
rdbMujer = tk.Radiobutton(ventana, text= "Mujer", variable= var_genero, value = 2)
rdbMujer.pack()

#Botones
btnBorrar = tk.Button(ventana, text= "Borrar valores", command = borrar_fun)
btnBorrar.pack()
btnGuardar = tk.Button(ventana, text= "Guardar", command= guardar_valores)
btnGuardar.pack()

ventana.mainloop()
