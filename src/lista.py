def estaEnRango(valor, minimo, maximo):
    return minimo <= valor <= maximo


def estaEnLista(valor, lista):
    return valor in lista


def main():
    lista = [6, 14, 11, 3, 2, 1, 15, 19]
    try:
        numero = int(input("Introduce un número del 1 al 20: "))
    except ValueError:
        print("Eso no es un número")
        return

    if not estaEnRango(numero, 1, 20):
        print("El número no está entre 1 y 20")
    elif estaEnLista(numero, lista):
        print("El número está en la lista")
    else:
        print("El número no está en la lista")


if __name__ == "__main__":
    main()
