import csv
from datetime import datetime
from pathlib import Path
try:
    from S04_Projeto_quimica import calcular_massa_molar, criar_tabela_periodica
    from formula import FormulaError, interpretar_formula
except ImportError:

    class FormulaError(Exception):
        pass

    def criar_tabela_periodica():
        return {'H': ['Hidrogênio', 1.00794], 'He': ['Hélio', 4.002602], 'Li': ['Lítio', 6.941], 'Be': ['Berílio', 9.012182], 'B': ['Boro', 10.811], 'C': ['Carbono', 12.0107], 'N': ['Nitrogênio', 14.0067], 'O': ['Oxigênio', 15.9994], 'F': ['Flúor', 18.9984032], 'Ne': ['Neônio', 20.1797], 'Na': ['Sódio', 22.98976928], 'Mg': ['Magnésio', 24.305], 'Al': ['Alumínio', 26.9815386], 'Si': ['Silício', 28.0855], 'P': ['Fósforo', 30.973762], 'S': ['Enxofre', 32.065], 'Cl': ['Cloro', 35.453], 'K': ['Potássio', 39.0983], 'Ca': ['Cálcio', 40.078], 'Fe': ['Ferro', 55.845], 'Cu': ['Cobre', 63.546], 'Zn': ['Zinco', 65.38], 'Ag': ['Prata', 107.8682], 'I': ['Iodo', 126.90447], 'Ba': ['Bário', 137.327], 'Au': ['Ouro', 196.966569], 'Pb': ['Chumbo', 207.2]}

    def interpretar_formula(formula, tabela_periodica):
        formula = formula.strip()
        if not formula:
            raise FormulaError('A fórmula química não pode ficar vazia.')

        def ler_grupo(indice):
            contagem = {}
            while indice < len(formula):
                caractere = formula[indice]
                if caractere == '(':
                    (sub_contagem, indice) = ler_grupo(indice + 1)
                    if indice >= len(formula) or formula[indice] != ')':
                        raise FormulaError('Parênteses não fechados na fórmula.')
                    indice += 1
                    inicio_num = indice
                    while indice < len(formula) and formula[indice].isdigit():
                        indice += 1
                    multiplicador = int(formula[inicio_num:indice]) if inicio_num < indice else 1
                    if multiplicador <= 0:
                        raise FormulaError('Multiplicador inválido na fórmula.')
                    for (simbolo, qtd) in sub_contagem.items():
                        contagem[simbolo] = contagem.get(simbolo, 0) + qtd * multiplicador
                elif caractere == ')':
                    return (contagem, indice)
                elif caractere.isupper():
                    inicio_simbolo = indice
                    indice += 1
                    while indice < len(formula) and formula[indice].islower():
                        indice += 1
                    simbolo = formula[inicio_simbolo:indice]
                    if simbolo not in tabela_periodica:
                        raise FormulaError(f'Elemento desconhecido: {simbolo}')
                    inicio_num = indice
                    while indice < len(formula) and formula[indice].isdigit():
                        indice += 1
                    quantidade = int(formula[inicio_num:indice]) if inicio_num < indice else 1
                    if quantidade <= 0:
                        raise FormulaError('Quantidade inválida na fórmula.')
                    contagem[simbolo] = contagem.get(simbolo, 0) + quantidade
                else:
                    raise FormulaError(f'Caractere inválido na fórmula: {caractere}')
            return (contagem, indice)
        (resultado, pos_final) = ler_grupo(0)
        if pos_final != len(formula) or not resultado:
            raise FormulaError('Fórmula química malformada.')
        return [[simbolo, qtd] for (simbolo, qtd) in resultado.items()]

    def calcular_massa_molar(componentes, tabela_periodica):
        total = 0.0
        for (simbolo, quantidade) in componentes:
            if simbolo not in tabela_periodica:
                raise FormulaError(f'Elemento desconhecido: {simbolo}')
            massa_atomica = tabela_periodica[simbolo][1]
            total += massa_atomica * quantidade
        return total

def calcular_massa_molar_formula(formula, tabela_periodica):
    if not formula or not formula.strip():
        raise FormulaError('A fórmula química não pode ficar vazia.')
    componentes = interpretar_formula(formula, tabela_periodica)
    return calcular_massa_molar(componentes, tabela_periodica)

def calcular_numero_mols(massa_amostra, massa_molar):
    if massa_amostra <= 0:
        raise ValueError('A massa da amostra deve ser maior que zero.')
    if massa_molar <= 0:
        raise ValueError('A massa molar deve ser maior que zero.')
    return massa_amostra / massa_molar

def calcular_composicao_percentual(formula, tabela_periodica):
    if not formula or not formula.strip():
        raise FormulaError('A fórmula química não pode ficar vazia.')
    componentes = interpretar_formula(formula, tabela_periodica)
    massa_molar_total = calcular_massa_molar(componentes, tabela_periodica)
    totais_por_elemento = {}
    for (simbolo, quantidade) in componentes:
        massa_elemento = tabela_periodica[simbolo][1] * quantidade
        totais_por_elemento[simbolo] = totais_por_elemento.get(simbolo, 0.0) + massa_elemento
    composicao = {}
    for (simbolo, massa_elemento) in totais_por_elemento.items():
        composicao[simbolo] = massa_elemento / massa_molar_total * 100.0
    return composicao

def analisar_amostra(formula, massa_amostra, tabela_periodica):
    massa_molar = calcular_massa_molar_formula(formula, tabela_periodica)
    numero_mols = calcular_numero_mols(massa_amostra, massa_molar)
    composicao = calcular_composicao_percentual(formula, tabela_periodica)
    return {'formula': formula.strip(), 'massa_amostra': float(massa_amostra), 'massa_molar': massa_molar, 'numero_mols': numero_mols, 'composicao': composicao}

def salvar_historico_csv(resultado, caminho_arquivo='historico_amostras.csv'):
    arquivo = Path(caminho_arquivo)
    arquivo_existe = arquivo.exists() and arquivo.stat().st_size > 0
    composicao_formatada = '; '.join((f'{simbolo}:{percentual:.2f}%' for (simbolo, percentual) in resultado['composicao'].items()))
    with arquivo.open(mode='a', newline='', encoding='utf-8') as f:
        escritor = csv.writer(f)
        if not arquivo_existe:
            escritor.writerow(['data_hora', 'formula', 'massa_amostra_g', 'massa_molar_g_mol', 'numero_mols', 'composicao_percentual'])
        escritor.writerow([datetime.now().strftime('%Y-%m-%d %H:%M:%S'), resultado['formula'], f"{resultado['massa_amostra']:.5f}", f"{resultado['massa_molar']:.5f}", f"{resultado['numero_mols']:.5f}", composicao_formatada])
    return str(arquivo)

def main():
    tabela_periodica = criar_tabela_periodica()
    print('=== Analisador Estequiométrico de Amostras Químicas ===')
    formula = input('Digite a fórmula química da amostra (ex: H2O, Ca(OH)2): ')
    try:
        massa_amostra = float(input('Digite a massa da amostra em gramas: '))
        resultado = analisar_amostra(formula, massa_amostra, tabela_periodica)
    except FormulaError as erro:
        print(f'Fórmula inválida: {erro}')
        return
    except ValueError as erro:
        print(f'Entrada inválida: {erro}')
        return
    print(f"\nFórmula: {resultado['formula']}")
    print(f"Massa molar: {resultado['massa_molar']:.5f} g/mol")
    print(f"Quantidade: {resultado['numero_mols']:.5f} mols")
    print('Composição percentual em massa:')
    for (simbolo, percentual) in resultado['composicao'].items():
        nome_elemento = tabela_periodica[simbolo][0]
        print(f'  - {simbolo} ({nome_elemento}): {percentual:.2f}%')
    caminho_salvo = salvar_historico_csv(resultado)
    print(f'\nAnálise registrada com sucesso em: {caminho_salvo}')
if __name__ == '__main__':
    main()