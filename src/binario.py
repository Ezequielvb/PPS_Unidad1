def esBinario(strbinario):
    if strbinario == "":
        return False
    for c in strbinario:
        if c != "0" and c != "1":
            return False
    return True


def main():
    numero = input("Introduce un número binario: ").strip()
    if esBinario(numero):
        print("En decimal es:", int(numero, 2))
    else:
        print("Eso no es un número binario")


if __name__ == "__main__":
    main()
