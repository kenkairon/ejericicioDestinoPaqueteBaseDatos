# menus/menu_paquete.py
from models.paquete import PaqueteTuristico
from models.destino import Destino
from tabulate import tabulate

def menu_paquete():
    while True:
        print("\n===== MENÚ PAQUETE TURÍSTICO =====")
        print("1. Agregar paquete")
        print("2. Mostrar paquetes")
        print("3. Modificar paquete (simple)")
        print("4. Eliminar paquete")
        print("5. Asociar destino a paquete")
        print("6. Desasociar destino de paquete")
        print("7. Mostrar destinos de un paquete")
        print("0. Volver al menú principal")

        op = input("Opción: ").strip()

        if op == "1":
            try:
                nombre = input("Nombre: ").strip()
                descripcion = input("Descripción: ").strip()
                f_ini = input("Fecha inicio (YYYY-MM-DD) o enter: ").strip() or None
                f_fin = input("Fecha fin (YYYY-MM-DD) o enter: ").strip() or None
                precio = float(input("Precio total: ").strip())
                cupos = int(input("Cupos disponibles: ").strip())
                estado = input("Estado (ej. Activo): ").strip() or "Activo"
                ids = input("IDs de destinos asociados (separados por comas) o enter: ").strip()
                destinos_ids = [int(x.strip()) for x in ids.split(",")] if ids else None
                PaqueteTuristico.agregar_paquete(nombre, descripcion, f_ini, f_fin, precio, cupos, estado, destinos_ids)
            except ValueError:
                print("Precio o cupos inválidos.")
        elif op == "2":
            PaqueteTuristico.mostrar_paquetes()
        elif op == "3":
            # modificación simple usando UPDATE directo
            try:
                idP = int(input("ID a modificar: ").strip())
                nombre = input("Nuevo nombre (enter para mantener): ")
                descripcion = input("Nueva descripción (enter para mantener): ")
                f_ini = input("Nueva fecha inicio (YYYY-MM-DD) o enter: ").strip()
                f_fin = input("Nueva fecha fin (YYYY-MM-DD) o enter: ").strip()
                precio_in = input("Nuevo precio (enter para mantener): ").strip()
                cupos_in = input("Nuevos cupos (enter para mantener): ").strip()
                estado = input("Nuevo estado (enter para mantener): ").strip()

                cambios = {}
                if nombre.strip(): cambios['nombre'] = nombre
                if descripcion.strip(): cambios['descripcion'] = descripcion
                if f_ini: cambios['fecha_inicio'] = f_ini
                if f_fin: cambios['fecha_fin'] = f_fin
                if precio_in: cambios['precio_total'] = float(precio_in)
                if cupos_in: cambios['cupos_disponibles'] = int(cupos_in)
                if estado.strip(): cambios['estado'] = estado

                if cambios:
                    from models.db_connection import conectar
                    conn = conectar()
                    cur = conn.cursor()
                    campos = ", ".join(f"{k} = %s" for k in cambios.keys())
                    vals = list(cambios.values()) + [idP]
                    sql = f"UPDATE paquete SET {campos} WHERE idPaquete = %s"
                    cur.execute(sql, tuple(vals))
                    conn.commit()
                    cur.close()
                    conn.close()
                    print("Paquete modificado con éxito.\n")
                else:
                    print("No se ingresaron cambios.")
            except ValueError:
                print("ID, precio o cupos inválidos.")
        elif op == "4":
            try:
                idP = int(input("ID del paquete a eliminar: ").strip())
                confirm = input("Confirmar eliminación (s/n): ").strip().lower()
                if confirm == 's':
                    PaqueteTuristico.eliminar_paquete(idP)
            except ValueError:
                print("ID inválido.")
        elif op == "5":
            try:
                idP = int(input("ID paquete: ").strip())
                idD = int(input("ID destino a asociar: ").strip())
                destinos = Destino.listar_destinos()
                if any(d['idDestino'] == idD for d in destinos):
                    PaqueteTuristico.asociar_destino(idP, idD)
                else:
                    print("Destino no encontrado.")
            except ValueError:
                print("ID inválido.")
        elif op == "6":
            try:
                idP = int(input("ID paquete: ").strip())
                idD = int(input("ID destino a desasociar: ").strip())
                PaqueteTuristico.desasociar_destino(idP, idD)
            except ValueError:
                print("ID inválido.")
        elif op == "7":
            try:
                idP = int(input("ID paquete: ").strip())
                rows = PaqueteTuristico.obtener_destinos_de_paquete(idP)
                if not rows:
                    print("No hay destinos asociados.\n")
                else:
                    table = [[r['idDestino'], r['nombre'], r['descripcion'] or '', r['actividades'] or '', f"${r['costo']:.2f}" if r['costo'] is not None else ''] for r in rows]
                    print("\n--- DESTINOS DEL PAQUETE ---")
                    print(tabulate(table, headers=["ID","Nombre","Descripción","Actividades","Costo"], tablefmt="rounded_outline"))
                    print()
            except ValueError:
                print("ID inválido.")
        elif op == "0":
            break
        else:
            print("Opción inválida.")

