"""Demonstra listas, valores padrão e seleção aleatória."""

import random


def main():
    numeros = [16.2, 75.1, 52.3]
    print(f"números {numeros}")

    anexar_numeros_aleatorios(numeros)
    print(f"números {numeros}")

    anexar_numeros_aleatorios(numeros, 3)
    print(f"números {numeros}")

    palavras = []
    anexar_palavras_aleatorias(palavras)
    print(f"palavras {palavras}")

    anexar_palavras_aleatorias(palavras, 5)
    print(f"palavras {palavras}")


def anexar_numeros_aleatorios(lista_de_numeros, quantidade=1):
    """Acrescenta à lista a quantidade solicitada de números entre 0 e 100."""
    for _ in range(quantidade):
        numero = round(random.uniform(0, 100), 1)
        lista_de_numeros.append(numero)


def anexar_palavras_aleatorias(lista_palavras, quantidade=1):
    """Acrescenta à lista a quantidade solicitada de palavras aleatórias."""
    palavras_disponiveis = [
        "caderno",
        "carro",
        "nuvem",
        "pássaro",
        "rio",
        "árvore",
        "verdade",
        "água",
    ]

    for _ in range(quantidade):
        lista_palavras.append(random.choice(palavras_disponiveis))


if __name__ == "__main__":
    main()
