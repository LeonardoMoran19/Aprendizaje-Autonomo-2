import secrets
import string


def main():
    print("=== GENERADOR DE CONTRASEÑAS: ===")
    entrada = input("Ingresa la longitud (15 a 64): ").strip()

    #comprobar que el usuario ingresó un número entero.
    if not entrada.isdigit():
        print("Error: debes ingresar un número entero.")
        return

    longitud = int(entrada)
    if longitud < 15 or longitud > 64:
        print("Error: la longitud debe estar entre 15 y 64.")
        return

    incluir_numeros = input("¿Incluir números? (s/n): ").strip().lower()

    caracteres_permitidos = string.ascii_lowercase
    if incluir_numeros == "s":
        caracteres_permitidos += string.digits

    #agregar un carácter aleatorio en cada posición.
    contrasena = ""
    for _ in range(longitud):
        contrasena += secrets.choice(caracteres_permitidos)

    print("\nContraseña generada:", contrasena)


if __name__ == "__main__":
    main()
