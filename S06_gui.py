import math
import tkinter as tk
from S06_entrada_numero import EntradaDecimal, EntradaInteiro


def calcular_volume(largura, proporcao, diametro):
    """Calcula o volume aproximado de um pneu em litros."""
    return (
        math.pi
        * largura
        * largura
        * proporcao
        * (largura * proporcao + 2540 * diametro)
        / 10_000_000_000
    )


def main():
    raiz = tk.Tk()
    raiz.title("Volume do Pneu")
    raiz.resizable(False, False)

    janela_principal = tk.Frame(raiz, padx=12, pady=10)
    janela_principal.pack()

    tk.Label(janela_principal, text="Largura (80–300 mm):").grid(
        row=0, column=0, padx=4, pady=4, sticky="e"
    )
    tk.Label(janela_principal, text="Proporção (30–90):").grid(
        row=1, column=0, padx=4, pady=4, sticky="e"
    )
    tk.Label(janela_principal, text="Diâmetro (7–30 pol.):").grid(
        row=2, column=0, padx=4, pady=4, sticky="e"
    )

    caixa_largura = EntradaInteiro(
        janela_principal, limite_minimo=80, limite_maximo=300, width=12
    )
    caixa_proporcao = EntradaInteiro(
        janela_principal, limite_minimo=30, limite_maximo=90, width=12
    )
    caixa_diametro = EntradaDecimal(
        janela_principal, limite_minimo=7.0, limite_maximo=30.0, width=12
    )
    caixa_largura.grid(row=0, column=1, padx=4, pady=4, sticky="w")
    caixa_proporcao.grid(row=1, column=1, padx=4, pady=4, sticky="w")
    caixa_diametro.grid(row=2, column=1, padx=4, pady=4, sticky="w")

    tk.Label(janela_principal, text="Volume:").grid(
        row=3, column=0, padx=4, pady=4, sticky="e"
    )
    rotulo_resultado = tk.Label(janela_principal, width=14, anchor="w")
    rotulo_resultado.grid(row=3, column=1, padx=4, pady=4, sticky="w")
    tk.Label(janela_principal, text="litros").grid(
        row=3, column=2, padx=4, pady=4, sticky="w"
    )

    rotulo_status = tk.Label(
        janela_principal, text="", anchor="w", fg="red", wraplength=320
    )
    rotulo_status.grid(
        row=5, column=0, columnspan=3, padx=4, pady=4, sticky="w"
    )

    def calcular(evento=None):
        if evento is not None:
            evento.widget.focus_set()

        try:
            largura = caixa_largura.obter()
            proporcao = caixa_proporcao.obter()
            diametro = caixa_diametro.obter()
        except ValueError:
            rotulo_resultado.config(text="")
            rotulo_status.config(
                text="Insira valores válidos dentro dos limites indicados."
            )
            return

        volume = calcular_volume(largura, proporcao, diametro)
        rotulo_resultado.config(text=f"{volume:.2f}")
        rotulo_status.config(text="")

    def limpar():
        caixa_largura.limpar()
        caixa_proporcao.limpar()
        caixa_diametro.limpar()
        rotulo_resultado.config(text="")
        rotulo_status.config(text="")
        caixa_largura.focus()

    tk.Button(
        janela_principal, text="Calcular volume", command=calcular
    ).grid(row=4, column=1, padx=4, pady=8, sticky="w")
    tk.Button(janela_principal, text="Limpar", command=limpar).grid(
        row=4, column=2, padx=4, pady=8, sticky="w"
    )

    for caixa in (caixa_largura, caixa_proporcao, caixa_diametro):
        caixa.bind("<Return>", calcular)

    caixa_largura.focus()
    raiz.mainloop()


if __name__ == "__main__":
    main()