# menus/menu_destino.py
from models.destino import Destino

def menu_destino():
    while True:
        print("\n===== MENÚ DESTINO =====")
        print("1. Agregar destino")
        print("2. Mostrar destinos")
        print("3. Modificar destino")
        print("4. Eliminar destino")
        print("0. Volver al menú principal")

        op = input("Seleccione opción: ").strip()

        if op == "1":
            try:
                nombre = input("Nombre: ").strip()
                descripcion = input("Descripción: ").strip()
                actividades = input("Actividades: ").strip()
                costo = float(input("Costo: ").strip())
                Destino.agregar_destino(nombre, descripcion, actividades, costo)
            except ValueError:
                print("Costo inválido. Debe ser número.")
        elif op == "2":
            Destino.mostrar_destinos()
        elif op == "3":
            try:
                idD = int(input("ID a modificar: ").strip())
                nombre = input("Nuevo nombre (enter para mantener): ")
                descripcion = input("Nueva descripción (enter para mantener): ")
                actividades = input("Nuevas actividades (enter para mantener): ")
                costo_input = input("Nuevo costo (enter para mantener): ")

                cambios = {}
                if nombre.strip(): cambios['nombre'] = nombre
                if descripcion.strip(): cambios['descripcion'] = descripcion
                if actividades.strip(): cambios['actividades'] = actividades
                if costo_input.strip(): cambios['costo'] = float(costo_input)

                Destino.modificar_destino(idD, cambios)
            except ValueError:
                print("ID o costo inválido.")
        elif op == "4":
            try:
                idD = int(input("ID a eliminar: ").strip())
                confirm = input("Confirmar eliminación (s/n): ").strip().lower()
                if confirm == 's':
                    Destino.eliminar_destino(idD)
            except ValueError:
                print("ID inválido.")
        elif op == "0":
            break
        else:
            print("Opción inválida.")
