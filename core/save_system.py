import json
import os

SAVE_FILE = "savegame.json"

def guardar_partida(datos):
    with open(SAVE_FILE, 'w') as f:
        json.dump(datos, f)
    print("\n[!] Partida guardada correctamente.")

def cargar_partida():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, 'r') as f:
            return json.load(f)
    return None

