# menus/menu_principal.py
from models.db_connection import crear_tablas
from menus.menu_destino import menu_destino
from menus.menu_paquete import menu_paquete

def menu_principal():   
    # crear tablas (si no existen)
    try:
        crear_tablas()
    except Exception as e:
        print("Error al crear las tablas / conectar a la BD:", e)
        return

    while True:
        print("\n===== SISTEMA TURISMO (MySQL) =====")
        print("1. Menú Destino")
        print("2. Menú Paquete Turístico")
        print("0. Salir")

        op = input("Seleccione opción: ").strip()

        if op == "1":
            menu_destino()
        elif op == "2":
            menu_paquete()
        elif op == "0":
            print("Saliendo. ¡Hasta luego!")
            break
        else:
            print("Opción inválida.")
