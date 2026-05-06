import flet as ft

def main(page: ft.Page):
    # --- CONFIGURACIÓN DE LA VENTANA ---
    page.title = "MATHFEST"
    page.window_width = 500
    page.window_height = 600
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#1a1a1a"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # --- ELEMENTOS GLOBALES ---
    #LABEL DE BIENVENIDA
    label_titulo = ft.Text("Bienvenidos al MATHFEST", size=25, weight="bold", color="white")
    #INPUT PARA EL NOMBRE
    entrada_nombre = ft.TextField(label="Ingrese su Nombre", width=300, border_radius=10)
    #MENSAJE QUE SE VE EN EL ENTRY
    label_mensaje = ft.Text("", size=16)

    # Contenedor para las imágenes (usando una fila para ponerlas a los lados)
    #ALMACENAMIENTO DE IMAGENES
    img_calcula = ft.Image(src="Img/Calcula.png", width=100, height=100)
    img_cere = ft.Image(src="Img/cere.png", width=100, height=100)


    def limpiar_y_actualizar(nuevos_controles):
        #FUNCIÓN PARA LIMPIAR LA PANTALLA Y AGREGAR NUEVOS CONTROLES
        page.controls.clear()
        #MANTENER LAS IMAGENES EN LA PANTALLA
        page.add(
            ft.Row([img_calcula, ft.Column(nuevos_controles, horizontal_alignment="center"), img_cere], 
                   alignment="center")
        )
        #ACTUALIZAR LA PANTALLA
        page.update()

    def mostrar_pantalla_inicial(e=None):
        #PANTALLA INICIAL CON EL NOMBRE Y EL BOTÓN DE INGRESAR
        label_mensaje.value = ""
        limpiar_y_actualizar([
            #
            label_titulo,
            ft.Container(height=20),
            ft.Text("Ingrese su Nombre", size=20),
            entrada_nombre,
            label_mensaje,
            ft.ElevatedButton("Ingresar", on_click=validar_ingreso, bgcolor="purple", color="white")
        ])

    def validar_ingreso(e):
        #SI ESTÁ VACIO EL NOMBRE, MOSTRAR MENSAJE DE ERROR
        if entrada_nombre.value == "":
            label_mensaje.value = "Por favor, ingrese su nombre"
            label_mensaje.color = "red"
            page.update()
        else:
            mostrar_menu_operaciones()

    def mostrar_menu_operaciones(e=None):
        nombre = entrada_nombre.value
        limpiar_y_actualizar([
            label_titulo,
            ft.Text(f"Buenos días {nombre}, Bienvenid@", size=18, color="blue"),
            ft.Text("¿Qué operación desea realizar?", size=20),
            ft.Container(height=10),
            ft.ElevatedButton("Operaciones Compuestas", width=300, on_click=mostrar_operaciones),
            ft.ElevatedButton("Gráficas", width=300, on_click=mostrar_graficas), # Aquí puedes agregar la función correspondiente
            ft.ElevatedButton("Ecuaciones", width=300, on_click=mostrar_ecuaciones),
            ft.ElevatedButton("Cerrar Sesión", width=300, on_click=mostrar_pantalla_inicial, bgcolor="red", color="white")
        ])

    def mostrar_operaciones(e):
        # Esta es la pantalla de la operación individual
        limpiar_y_actualizar([
            ft.Text("Operaciones Compuestas", size=25, weight="bold"),
            ft.Container(height=100), # Espacio para el contenido de la suma
            ft.ElevatedButton("Regresar", on_click=mostrar_menu_operaciones, bgcolor="purple", color="white")
        ])

    def mostrar_graficas(e):
        # Esta es la pantalla de la operación individual
        limpiar_y_actualizar([
            ft.Text("Gráficas", size=25, weight="bold"),
            ft.Container(height=100), # Espacio para el contenido de la suma
            ft.ElevatedButton("Regresar", on_click=mostrar_menu_operaciones, bgcolor="purple", color="white")
        ])

    def mostrar_ecuaciones(e):
        # Esta es la pantalla de la operación individual
        limpiar_y_actualizar([
            ft.Text("Ecuaciones", size=25, weight="bold"),
            ft.Container(height=100), # Espacio para el contenido de la suma
            ft.ElevatedButton("Regresar", on_click=mostrar_menu_operaciones, bgcolor="purple", color="white")
        ])

    # --- INICIO DE LA APLICACIÓN ---
    mostrar_pantalla_inicial()

# Ejecutar la aplicación
ft.app(target=main)
