#Taller final de Keyner Andrey Gallego Lizarazo
#Y Luciana Orozco Montoya
#Menu
MENU_OPCIONES = [
    "Agregar tarea",
    "Listar tareas",
    "Actualizar tarea",
    "Eliminar tarea",
    "Marcar completada",
    "Salir"
]

tareas = []
contador_id = 1
#Mostrar menu
def mostrar_menu():
    print("="*50)
    print("Gestor de Tareas")
    print("==ProductiveMind==")
    print("="*50)
    print("1.Agregar tarea")
    print("2.Listar Tareas")
    print("3.Actualizar Tarea")
    print("4.Eliminar Tarea")
    print("5.Marcar tarea como completada")
    print("6.salir")
#Agregar Tarea
def agregar_tarea():
    global contador_id
    titulo = input("Ingrese un titulo para la nueva tarea: ")
    descripcion = input("Ingrese una descripcion: ")

    tarea = {
        "id": contador_id,
        "titulo": titulo,
        "descripcion": descripcion,
        "completada": False
    }
    tareas.append(tarea)
    contador_id += 1
    print("Tarea Agregada")
#Ver tareas
def listar_tareas():
    if len(tareas) == 0:
        print("No hay tareas")
        return
    for tarea in tareas:
        print("ID", tarea["id"])
        print("Titulo", tarea["titulo"])
        print("Descripcion:", tarea["descripcion"])
        print("Completada:", tarea["completada"])
        print()
#Actualizar tarea
def actualizar_tarea():
    id_buscar = int(input("Ingrese el ID de la tarea: "))
    for tarea in tareas:
        if tarea["id"] == id_buscar:
                nuevo_titulo = input("Nuevo titulo: ")
                nueva_des = input("Nueva descripcion: ")
                tarea["titulo"] = nuevo_titulo
                tarea["descripcion"] = nueva_des
                print("tareas actualizadas")
                return
        print("No se encontro tarea con el ID")
#Eliminar tarea
def eliminar_tarea():
    id_buscar = int(input("Ingrese el ID de la tarea: "))

    for tarea in tareas:
        if tarea["id"] == id_buscar:
            tareas.remove(tarea)
            print("Tarea eliminada.")
            return
    print("No se encontró una tarea con ese ID.")
#Marcar tarea como completada
def marcar_completada():
    id_buscar = int(input("Ingrese el ID de la tarea: "))

    for tarea in tareas:
        if tarea["id"] == id_buscar:
            tarea["completada"] = True
            print("Tarea marcada como completada.")
            return

    print("No se encontró una tarea con ese ID.")
#Ejeccucion del menu
while True:
    mostrar_menu()

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_tarea()

    elif opcion == "2":
        listar_tareas()
    
    elif opcion == "3":
        actualizar_tarea()

    elif opcion == "4":
        eliminar_tarea()
    elif opcion == "5":
        marcar_completada()

    elif opcion == "6":
        print("Programa finalizado ")
        print("Gracias por usar ProductiveMind")
        break

    else:
        print("Opción inválida")