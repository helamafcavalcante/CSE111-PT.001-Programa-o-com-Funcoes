# Melhoria implementada:
# Após calcular o volume do pneu, o programa pergunta
# ao usuário se deseja comprar o pneu. Se a resposta
# for "sim", o programa solicita e registra o telefone
# do cliente no arquivo volumes.txt.
import math
from datetime import datetime

data_agora = datetime.now()

largura = int(input("Digite a largura do pneu em mm: "))
perfil = int(input("Digite o perfil do pneu: "))
diametro = int(input("Digite o diâmetro da roda em polegadas: "))

volume = (math.pi * (largura * largura) * perfil * (largura * perfil + 2540 * diametro )) / 10**10

compra = input("Você deseja comparar o pneu? sim ou não? ").strip().lower()
if compra == "sim":
    telefone = (input("qual seu número de telefone? "))
    with open("volumes.txt", mode="a", encoding="utf-8") as arquivo_volume:
        print(f"{data_agora:%Y-%m-%d}, {largura}, {perfil}, {diametro}, {volume:.2f}, {telefone}", file=arquivo_volume)
else:
    with open("volumes.txt", mode="a", encoding="utf-8") as arquivo_volume:
            print(f"{data_agora:%Y-%m-%d}, {largura}, {perfil}, {diametro}, {volume:.2f}", file=arquivo_volume)
print (f"O volume aproximado é de {volume:.2f} litros")