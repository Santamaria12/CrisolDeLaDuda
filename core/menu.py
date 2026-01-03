import os
from core.utils import Colores, tipear
from core.save_system import cargar_partida
from core.updater import check_updates

VERSION_ACTUAL = "0.1-alpha"

def menu_principal():
    os.system('clear')
    print(f"{Colores.CYAN}=========================================")
    print("          EL CRISOL DE LA DUDA           ")
    print(f"            Versión: {VERSION_ACTUAL}      ")
    print(f"========================================={Colores.RESET}")
    
    print(f"1. {Colores.VERDE}Nueva Partida{Colores.RESET}")
    
    # Lógica para mostrar opción de carga
    save = cargar_partida()
    if save:
        print(f"2. {Colores.AMARILLO}Continuar (Cap: {save['capitulo']}){Colores.RESET}")
    else:
        print(f"2. {Colores.BLANCO}Continuar (Sin partidas){Colores.RESET}")
        
    print(f"3. {Colores.AZUL}Buscar Actualización{Colores.RESET}")
    print(f"4. {Colores.ROJO}Salir{Colores.RESET}")
    
    return input("\nElige una opción: ")

