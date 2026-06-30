import sqlite3

def inicializar_db():
    conn = sqlite3.connect("usuarios_api.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS historial (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ciudad TEXT,
            temperatura REAL,
            fecha TIMESTAMP DEFAULT (datetime('now', 'localtime'))
        )
    """)
    conn.commit()
    conn.close()

def guardar_consulta(ciudad, temperatura):
    conn = sqlite3.connect("usuarios_api.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO historial (ciudad, temperatura) VALUES (?, ?)", (ciudad, temperatura))
    conn.commit()
    conn.close()

def obtener_historial():
    conn = sqlite3.connect("usuarios_api.db")
    cursor = conn.cursor()
    cursor.execute("SELECT ciudad, temperatura, fecha FROM historial ORDER BY fecha DESC LIMIT 5")
    datos = cursor.fetchall()
    conn.close()
    return datos