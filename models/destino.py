# models/destino.py
from tabulate import tabulate
from models.db_connection import conectar

class Destino:

    @staticmethod
    def agregar_destino(nombre, descripcion, actividades, costo, idDestino=None):
        conn = conectar()
        cur = conn.cursor()
        if idDestino:
            cur.execute("""
                INSERT INTO destino (idDestino, nombre, descripcion, actividades, costo)
                VALUES (%s,%s,%s,%s,%s)
            """, (idDestino, nombre, descripcion, actividades, costo))
            inserted_id = idDestino
        else:
            cur.execute("""
                INSERT INTO destino (nombre, descripcion, actividades, costo)
                VALUES (%s,%s,%s,%s)
            """, (nombre, descripcion, actividades, costo))
            inserted_id = cur.lastrowid
        conn.commit()
        cur.close()
        conn.close()
        print(f"Destino agregado con éxito. ID = {inserted_id}\n")
        return inserted_id

    @staticmethod
    def listar_destinos():
        conn = conectar()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM destino ORDER BY idDestino")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows

    @staticmethod
    def mostrar_destinos():
        rows = Destino.listar_destinos()
        if not rows:
            print("No hay destinos.\n")
            return
        table = [[r['idDestino'], r['nombre'], r['descripcion'] or '', r['actividades'] or '', f"${r['costo']:.2f}" if r['costo'] is not None else ''] for r in rows]
        print("\n--- LISTA DE DESTINOS ---")
        print(tabulate(table, headers=["ID","Nombre","Descripción","Actividades","Costo"], tablefmt="rounded_outline"))
        print()

    @staticmethod
    def modificar_destino(idDestino, cambios: dict):
        if not cambios:
            print("No hay cambios.\n")
            return
        conn = conectar()
        cur = conn.cursor()
        campos = ", ".join(f"{k} = %s" for k in cambios.keys())
        vals = list(cambios.values()) + [idDestino]
        sql = f"UPDATE destino SET {campos} WHERE idDestino = %s"
        cur.execute(sql, tuple(vals))
        conn.commit()
        cur.close()
        conn.close()
        print("Destino modificado con éxito.\n")

    @staticmethod
    def eliminar_destino(idDestino):
        conn = conectar()
        cur = conn.cursor()
        cur.execute("DELETE FROM destino WHERE idDestino = %s", (idDestino,))
        conn.commit()
        cur.close()
        conn.close()
        print("Destino eliminado (si existía).\n")
