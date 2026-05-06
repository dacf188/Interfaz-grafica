import customtkinter as ctk
from PIL import Image

#MODO DE APARIENCIA NEGRO, CLARO O POR SISTEMA
ctk.set_appearance_mode("dark")
#TEMAS DE COLOR DE LA APLICACIÓN AZUL, AZUL OSCURO Y VERDE
ctk.set_default_color_theme("blue")
#SE CREA LA VENTANA PRINCIPAL
app = ctk.CTk()
#MEDIDAS DE LA VENTANA
app.geometry("500x500")
#TITULO DE LA VENTANA
app.title("MATHFEST")

#INSERTAR IMAGENES
def mostrar_imagen():
    #CREACIÓN DE ALMACENAMIENTO DE LA PRIMERA IMAGEN
    imagen1 = ctk.CTkImage(dark_image=Image.open("CALCULADORA/Img/Calcula.png"), size=(300,300))
    labelimg1 = ctk.CTkLabel(master=app, image=imagen1, text="", fg_color="transparent")
    labelimg1.place(relx=0.05,rely=0.5, anchor=ctk.W)
    #CREACIÓN DE ALMACENAMIENTO DE LA SEGUNDA IMAGEN
    imagen2 = ctk.CTkImage(dark_image=Image.open("CALCULADORA/Img/cere.png"), size=(300,300))
    labelimg2 = ctk.CTkLabel(master=app, image=imagen2, text="", fg_color="transparent")
    labelimg2.place(relx=1,rely=0.5, anchor=ctk.E)

#POR CADA ELEMENTO CREADO SE DEBERÁ TENER EN CUENTA LA POSICIÓN ES DECIR ATRIBUTOS
#SE CREA EL LABEL QUE APARECERÁ
labeltitulo = ctk.CTkLabel(master=app, text="Bienvenidos al MATHFEST", font=("Arial", 20))
labeltitulo.place(relx=0.5, rely=0.05, anchor=ctk.CENTER)
label1 = ctk.CTkLabel(master=app, text="Ingrese su Nombre", font=("Arial", 20))
label1.place(relx=0.5, rely=0.15, anchor=ctk.CENTER)

#SE CREA DONDE SE INGRESARÁ EL NOMBRE
entrada = ctk.CTkEntry(master=app)
entrada.place(relx=0.5, rely=0.25, anchor=ctk.CENTER)

#FUNCIÓN
def saludar():
    nombre = entrada.get()
    if nombre == "":
        label1.configure(text="Por favor, ingrese su nombre")
    else:
        label1.configure(text="Buenos días " + nombre + " Bienvenid@")
        label2 = ctk.CTkLabel(master=app, text="¿Qué operación desea realizar?", font=("Arial", 20))
        label2.place(relx=0.5, rely=0.22, anchor=ctk.CENTER)
        entrada.destroy()
        button.destroy()
    #LLAMAR A LA FUNCION DE LOS BOTONES
        opciones()

#CREACIÓN DE LOS BOTONES PARA LAS OPERACIONES
def opciones():
    limpiar_pantalla()
    buttons = ctk.CTkButton(master=app, text="Suma Y Resta", font=("Arial", 15), command= suma)
    buttons.place(relx=0.5, rely=0.3, anchor=ctk.CENTER)
    buttonm = ctk.CTkButton(master=app, text="Multiplicación", font=("Arial", 15))
    buttonm.place(relx=0.5, rely=0.4, anchor=ctk.CENTER)
    buttond = ctk.CTkButton(master=app, text="División", font=("Arial", 15))
    buttond.place(relx=0.5, rely=0.5, anchor=ctk.CENTER)
    buttong = ctk.CTkButton(master=app, text="Gráficas", font=("Arial", 15))
    buttong.place(relx=0.5, rely=0.6, anchor=ctk.CENTER)

#SE CREA EL BOTON CON EL TEXTO Y EL COMANDO QUE SE EJECUTA EN LA TERMINAL
button = ctk.CTkButton(master=app, text="Ingresar", font=("Arial", 15), command=saludar)
#POSICION DEL BOTON
button.place(relx=0.5, rely=0.36, anchor=ctk.CENTER)

#CREACIÓN DE REGRESO
def limpiar_pantalla():
    for widget in app.winfo_children():
        if widget != labeltitulo and widget != label1:
            widget.destroy()

def suma ():
    limpiar_pantalla()
    labeltitulo.place_forget()
    labelsuma = ctk.CTkLabel(master=app, text="Suma y Resta", font=("Arial", 20))
    labelsuma.place(relx=0.5, rely=0.05, anchor=ctk.CENTER)
    buttonregresar = ctk.CTkButton(master=app, text="Regresar", command=menu, fg_color="blue")
    buttonregresar.place(relx=0.5, rely=0.9, anchor=ctk.CENTER)

def menu ():
    global labeltitulo
    labeltitulo.place(relx=0.5, rely=0.05, anchor=ctk.CENTER)
    opciones()


mostrar_imagen()
app.mainloop()