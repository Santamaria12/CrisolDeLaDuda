from core.menu import menu_principal, mostrar_banner
from core.utils import tipear, Colores
import sys

def iniciar_juego():
    while True:
        opcion = menu_principal()
        
        if opcion == "1":
            tipear(f"{Colores.AMARILLO}Iniciando historia...{Colores.RESET}")
            # Aquí llamaremos al capítulo 1 más adelante
            break
        elif opcion == "3":
            print("Conectando con GitHub para buscar actualizaciones...")
            # Aquí irá la lógica de Git más adelante
            input("Presiona Enter para volver...")
        elif opcion == "4":
            sys.exit()
        else:
            print("Opción no válida.")

