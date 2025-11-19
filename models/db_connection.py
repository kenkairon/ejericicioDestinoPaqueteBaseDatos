# models/db_connection.py
import os
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

load_dotenv()  # carga variables desde .env

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "turismo"),
    "port": int(os.getenv("DB_PORT", 3306))
}

def conectar():
    """
    Devuelve una conexión a la base de datos.
    Si la BD no existe, intenta crearla y reconectar.
    """
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except Error as e:
        msg = str(e).lower()
        # Si la BD no existe, la creamos usando conexión sin database
        if "unknown database" in msg or "database" in msg and "doesn't exist" in msg:
            cfg = DB_CONFIG.copy()
            cfg.pop("database", None)
            conn = mysql.connector.connect(**cfg)
            cur = conn.cursor()
            cur.execute(f"CREATE DATABASE IF NOT EXISTS `{DB_CONFIG['database']}` CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;")
            conn.commit()
            cur.close()
            conn.close()
            # reconectar ahora con la DB creada
            conn = mysql.connector.connect(**DB_CONFIG)
            return conn
        # Si es problema de credenciales, propagamos excepción con mensaje claro
        raise RuntimeError(f"Error al conectar a MySQL: {e}")

def crear_tablas():
    """Crea las tablas destino, paquete y paquete_destino si no existen."""
    conn = conectar()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS destino (
        idDestino INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(255) NOT NULL,
        descripcion TEXT,
        actividades TEXT,
        costo DECIMAL(10,2)
    ) ENGINE=InnoDB;
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS paquete (
        idPaquete INT AUTO_INCREMENT PRIMARY KEY,
        nombre VARCHAR(255) NOT NULL,
        descripcion TEXT,
        fecha_inicio DATE,
        fecha_fin DATE,
        precio_total DECIMAL(10,2),
        cupos_disponibles INT,
        estado VARCHAR(100)
    ) ENGINE=InnoDB;
    """)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS paquete_destino (
        idPaquete INT,
        idDestino INT,
        PRIMARY KEY (idPaquete, idDestino),
        CONSTRAINT fk_paquete FOREIGN KEY (idPaquete) REFERENCES paquete(idPaquete) ON DELETE CASCADE ON UPDATE CASCADE,
        CONSTRAINT fk_destino FOREIGN KEY (idDestino) REFERENCES destino(idDestino) ON DELETE CASCADE ON UPDATE CASCADE
    ) ENGINE=InnoDB;
    """)
    conn.commit()
    cur.close()
    conn.close()
