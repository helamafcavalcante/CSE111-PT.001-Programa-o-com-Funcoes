from datetime import datetime

taxa_desconto = 0.10
taxa_imposto = 0.06

subtotal = float(input("Digite o subtotal da compra: R$ "))

data_hora_atual = datetime.now()
dia_semana = data_hora_atual.weekday()


if (dia_semana == 1 or dia_semana == 2)  and subtotal >= 50:
    desconto = subtotal * taxa_desconto
    subtotal = subtotal - desconto

    print(f"Valor do desconto : R${desconto:.2f} ")

imposto = subtotal * taxa_imposto
total = subtotal + imposto
print(f"Valor do imposto sobre vendas: R${imposto:.2f}")    
print(f"Total: R$ {total:.2f}")

