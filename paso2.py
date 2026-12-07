import math
import secrets
import string


LONGITUD_MINIMA = 15
LONGITUD_MAXIMA = 64
SIMBOLOS = "!@#$%&*+-_?"


def pedir_longitud():
    """Solicita una longitud válida usando un bucle y condicionales."""
    while True:
        entrada = input("Longitud de la contraseña (15 a 64): ").strip()

        try:
            longitud = int(entrada)
        except ValueError:
            print("Error: debes ingresar un número entero.\n")
            continue

        if longitud < LONGITUD_MINIMA:
            print("Error: la longitud mínima es 15.\n")
        elif longitud > LONGITUD_MAXIMA:
            print("Error: la longitud máxima es 64.\n")
        else:
            return longitud


def preguntar_si_no(mensaje):
    """Acepta solamente 's' o 'n'."""
    while True:
        respuesta = input(mensaje + " (s/n): ").strip().lower()
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("Respuesta no válida. Escribe 's' o 'n'.")


def seleccionar_grupos():
    """Construye la lista de grupos de caracteres elegidos por el usuario."""
    print("\nSelecciona los tipos de caracteres:")
    grupos = []

    if preguntar_si_no("¿Incluir letras minúsculas?"):
        grupos.append(string.ascii_lowercase)
    if preguntar_si_no("¿Incluir letras mayúsculas?"):
        grupos.append(string.ascii_uppercase)
    if preguntar_si_no("¿Incluir números?"):
        grupos.append(string.digits)
    if preguntar_si_no("¿Incluir símbolos?"):
        grupos.append(SIMBOLOS)

    return grupos


def generar_contrasena(longitud, grupos):
    """Genera una contraseña y asegura un carácter de cada grupo seleccionado."""
    alfabeto = "".join(grupos)
    caracteres = []

    #un carácter aleatorio de cada tipo seleccionado.
    for grupo in grupos:
        caracteres.append(secrets.choice(grupo))

    #completar el resto de caracteres.
    for _ in range(longitud - len(caracteres)):
        caracteres.append(secrets.choice(alfabeto))

    #mezclar para que los caracteres obligatorios no queden siempre al inicio.
    secrets.SystemRandom().shuffle(caracteres)
    return "".join(caracteres)


def evaluar_seguridad(longitud, grupos):
    """Clasifica de manera orientativa la fortaleza según el tamaño del alfabeto."""
    cantidad_caracteres = sum(len(grupo) for grupo in grupos)
    bits_estimados = longitud * math.log2(cantidad_caracteres)

    if bits_estimados < 80:
        return "Moderada"
    elif bits_estimados < 120:
        return "Fuerte"
    else:
        return "Muy fuerte"


def main():
    print("=" * 45)
    print("      GENERADOR SEGURO DE CONTRASEÑAS")
    print("=" * 45)

    #permite generar varias contraseñas sin cerrar el programa.
    while True:
        print("\n1. Generar contraseña")
        print("2. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            longitud = pedir_longitud()
            grupos = seleccionar_grupos()

            if not grupos:
                print("\nError: selecciona al menos un tipo de carácter.")
                continue

            contrasena = generar_contrasena(longitud, grupos)
            nivel = evaluar_seguridad(longitud, grupos)

            print("\n--- RESULTADO ---")
            print("Contraseña generada:", contrasena)
            print("Longitud:", len(contrasena))
            print("Seguridad estimada:", nivel)
        elif opcion == "2":
            break
        else:
            print("Opción no válida. Selecciona 1 o 2.")


if __name__ == "__main__":
    main()
