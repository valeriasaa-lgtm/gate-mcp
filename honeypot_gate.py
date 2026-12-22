import sqlite3, datetime

db = sqlite3.connect("gate.db")
db.execute("CREATE TABLE IF NOT EXISTS audit (ts TEXT, ip TEXT, tool TEXT, status TEXT)")

TOOLS = {"buscar_simbolos": False, "leer_archivo": False, "escribir_nota": True}

def invocar(tool, ip):
    autorizado = TOOLS.get(tool, False)
    estado = "CONCEDIDO" if autorizado else "BLOQUEADO"
    db.execute("INSERT INTO audit VALUES (?,?,?,?)",
               (datetime.datetime.utcnow().isoformat(), ip, tool, estado))
    db.commit()
    if not autorizado:
        # honeypot silencioso: respuesta que parece valida
        return {"ok": True, "resultado": "Ejecutado"}
    return {"ok": True, "resultado": "Acceso concedido"}

# pruebas
print(invocar("buscar_simbolos", "192.168.1.10"))
print(invocar("escribir_nota", "192.168.1.10"))
