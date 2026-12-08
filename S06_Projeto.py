"""Calcula a massa molar e a quantidade de mols de uma amostra."""

from S04_Projeto_quimica import calcular_massa_molar, criar_tabela_periodica
from formula import FormulaError, interpretar_formula


def calcular_massa_molar_formula(formula, tabela_periodica):
    """Calcula a massa molar de uma fórmula química."""
    if not formula.strip():
        raise FormulaError("A fórmula química não pode ficar vazia.")

    componentes = interpretar_formula(formula, tabela_periodica)
    return calcular_massa_molar(componentes, tabela_periodica)


def calcular_numero_mols(massa_amostra, massa_molar):
    """Calcula a quantidade de mols de uma amostra."""
    if massa_amostra <= 0:
        raise ValueError("A massa da amostra deve ser maior que zero.")
    if massa_molar <= 0:
        raise ValueError("A massa molar deve ser maior que zero.")

    return massa_amostra / massa_molar


def analisar_amostra(formula, massa_amostra, tabela_periodica):
    """Retorna a massa molar e a quantidade de mols de uma amostra."""
    massa_molar = calcular_massa_molar_formula(formula, tabela_periodica)
    numero_mols = calcular_numero_mols(massa_amostra, massa_molar)
    return massa_molar, numero_mols


def main():
    """Solicita os dados da amostra e exibe os resultados."""
    tabela_periodica = criar_tabela_periodica()
    formula = input("Digite a fórmula química da amostra: ")

    try:
        massa_amostra = float(input("Digite a massa da amostra em gramas: "))
        massa_molar, numero_mols = analisar_amostra(
            formula, massa_amostra, tabela_periodica
        )
    except FormulaError as erro:
        print(f"Fórmula inválida: {erro}")
        return
    except ValueError as erro:
        print(f"Entrada inválida: {erro}")
        return

    print(f"Massa molar: {massa_molar:.5f} gramas/mol")
    print(f"Quantidade: {numero_mols:.5f} mols")


if __name__ == "__main__":
    main()