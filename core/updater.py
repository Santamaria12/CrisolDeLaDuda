import requests
from core.utils import Colores

REPO_VERSION_URL = "https://raw.githubusercontent.com/Santamaria12/CrisolDeLaDuda/main/version.txt"

def check_updates(version_actual):
    print(f"{Colores.AMARILLO}Buscando actualizaciones en GitHub...{Colores.RESET}")
    try:
        # Nota: Esto requiere que instales 'pip install requests' en Termux
        response = requests.get(REPO_VERSION_URL, timeout=5)
        version_remota = response.text.strip()
        
        if version_remota > version_actual:
            print(f"{Colores.VERDE}¡Nueva versión disponible: {version_remota}!{Colores.RESET}")
            print("Para actualizar, ejecuta: git pull origin main")
        else:
            print(f"{Colores.CYAN}Ya tienes la versión más reciente.{Colores.RESET}")
    except:
        print(f"{Colores.ROJO}No se pudo conectar con GitHub.{Colores.RESET}")

