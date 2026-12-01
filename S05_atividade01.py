from pathlib import Path


def main():
    caminho = Path(__file__).with_name("provincias.txt")

    with caminho.open("r", encoding="utf-8") as arquivo:
        provincias = [linha.strip() for linha in arquivo]

    print(provincias)

    provincias.pop(0)
    provincias.pop()

    for indice, provincia in enumerate(provincias):
        if provincia == "AB":
            provincias[indice] = "Alberta"


    quantidade = provincias.count("Alberta")
    print(f"Alberta aparece {quantidade} vezes na lista modificada.")


if __name__ == "__main__":
    main()