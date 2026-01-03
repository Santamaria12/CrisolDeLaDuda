import sys, time

class Colores:
    RESET = "\033[0m"
    ROJO = "\033[31m"
    VERDE = "\033[32m"
    AMARILLO = "\033[33m"
    AZUL = "\033[34m"
    CYAN = "\033[36m"
    BLANCO = "\033[37m"
    NEGRITA = "\033[1m"

def tipear(texto, velocidad=0.03):
    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()
        time.sleep(velocidad)
    print()

