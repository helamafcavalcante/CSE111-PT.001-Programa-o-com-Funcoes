def main():
    # Cria e exibe uma lista chamada frutas.
    lista_de_frutas = ["pêra", "banana", "maçã", "manga"]
    print(f"original: {lista_de_frutas}")

    # Inverte a ordem dos elementos da lista.
    lista_de_frutas.reverse()
    print(f"invertida: {lista_de_frutas}")

    # Anexa laranja ao final da lista.
    lista_de_frutas.append("laranja")
    print(f"anexação de laranja ao final: {lista_de_frutas}")

    # Insere cereja antes de maçã.
    indice_maca = lista_de_frutas.index("maçã")
    lista_de_frutas.insert(indice_maca, "cereja")
    print(f"inserção de cereja: {lista_de_frutas}")

    # Remove banana da lista.
    lista_de_frutas.remove("banana")
    print(f"remoção de banana: {lista_de_frutas}")

    # Remove e exibe o último elemento da lista.
    fruta_removida = lista_de_frutas.pop()
    print(f"remoção de {fruta_removida}: {lista_de_frutas}")

    # Classifica e exibe a lista.
    lista_de_frutas.sort()
    print(f"ordenada: {lista_de_frutas}")

    # Limpa e exibe a lista.
    lista_de_frutas.clear()
    print(f"vazia: {lista_de_frutas}")


if __name__ == "__main__":
    main()