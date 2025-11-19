# models/paquete.py
from tabulate import tabulate
from models.db_connection import conectar

class PaqueteTuristico:

    @staticmethod
    def agregar_paquete(nombre, descripcion, fecha_inicio, fecha_fin, precio_total, cupos_disponibles, estado, destinos_ids=None, idPaquete=None):
        conn = conectar()
        cur = conn.cursor()
        if idPaquete:
            cur.execute("""
                INSERT INTO paquete (idPaquete, nombre, descripcion, fecha_inicio, fecha_fin, precio_total, cupos_disponibles, estado)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """, (idPaquete, nombre, descripcion, fecha_inicio, fecha_fin, precio_total, cupos_disponibles, estado))
            inserted_id = idPaquete
        else:
            cur.execute("""
                INSERT INTO paquete (nombre, descripcion, fecha_inicio, fecha_fin, precio_total, cupos_disponibles, estado)
                VALUES (%s,%s,%s,%s,%s,%s,%s)
            """, (nombre, descripcion, fecha_inicio, fecha_fin, precio_total, cupos_disponibles, estado))
            inserted_id = cur.lastrowid

        # asociar destinos si vienen
        if destinos_ids:
            for idD in destinos_ids:
                cur.execute("INSERT IGNORE INTO paquete_destino (idPaquete, idDestino) VALUES (%s,%s)", (inserted_id, idD))

        conn.commit()
        cur.close()
        conn.close()
        print(f"Paquete agregado con éxito. ID = {inserted_id}\n")
        return inserted_id

    @staticmethod
    def listar_paquetes():
        conn = conectar()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM paquete ORDER BY idPaquete")
        paquetes = cur.fetchall()
        cur.close()
        conn.close()
        return paquetes

    @staticmethod
    def mostrar_paquetes():
        paquetes = PaqueteTuristico.listar_paquetes()
        if not paquetes:
            print("No hay paquetes turísticos.\n")
            return
        table = []
        for p in paquetes:
            table.append([
                p['idPaquete'],
                p['nombre'],
                p['descripcion'] or '',
                p['fecha_inicio'] or '',
                p['fecha_fin'] or '',
                f"${p['precio_total']:.2f}" if p['precio_total'] is not None else '',
                p['cupos_disponibles'],
                p['estado']
            ])
        print("\n--- LISTA DE PAQUETES ---")
        print(tabulate(table, headers=["ID","Nombre","Descripción","F. Inicio","F. Fin","Precio","Cupos","Estado"], tablefmt="rounded_outline"))
        print()

    @staticmethod
    def eliminar_paquete(idPaquete):
        conn = conectar()
        cur = conn.cursor()
        # cascade en FK borra relaciones, pero por seguridad:
        cur.execute("DELETE FROM paquete_destino WHERE idPaquete = %s", (idPaquete,))
        cur.execute("DELETE FROM paquete WHERE idPaquete = %s", (idPaquete,))
        conn.commit()
        cur.close()
        conn.close()
        print("Paquete eliminado.\n")

    @staticmethod
    def obtener_destinos_de_paquete(idPaquete):
        conn = conectar()
        cur = conn.cursor(dictionary=True)
        cur.execute("""
            SELECT d.idDestino, d.nombre, d.descripcion, d.actividades, d.costo
            FROM destino d
            JOIN paquete_destino pd ON d.idDestino = pd.idDestino
            WHERE pd.idPaquete = %s
        """, (idPaquete,))
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows

    @staticmethod
    def asociar_destino(idPaquete, idDestino):
        conn = conectar()
        cur = conn.cursor()
        cur.execute("INSERT IGNORE INTO paquete_destino (idPaquete, idDestino) VALUES (%s,%s)", (idPaquete, idDestino))
        conn.commit()
        cur.close()
        conn.close()
        print("Destino asociado al paquete.\n")

    @staticmethod
    def desasociar_destino(idPaquete, idDestino):
        conn = conectar()
        cur = conn.cursor()
        cur.execute("DELETE FROM paquete_destino WHERE idPaquete = %s AND idDestino = %s", (idPaquete, idDestino))
        conn.commit()
        cur.close()
        conn.close()
        print("Destino desasociado del paquete.\n")
