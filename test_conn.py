# test_conn.py
from models.db_connection import conectar

try:
    conn = conectar()
    print("Conexión OK:", conn.is_connected())
    conn.close()
except Exception as e:
    print("Error de conexión:", e)
    