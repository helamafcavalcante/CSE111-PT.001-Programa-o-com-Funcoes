"""
Quando você se exercita fisicamente para fortalecer seu coração,
deve manter sua frequência cardíaca dentro de uma faixa por pelo menos 20
minutos. Para encontrar essa faixa, subtraia sua idade de 220. Essa
diferença é sua frequência cardíaca máxima por minuto. Seu coração
simplesmente não baterá mais rápido que esse máximo (220 - idade).
Ao se exercitar para fortalecer seu coração, você deve manter sua
frequência cardíaca entre 65% e 85% da frequência cardíaca máxima.
"""
idade = int(input("Por favor, digite sua idade: "))
frequancia_maxima = 220 - idade
frequencia_65 = frequancia_maxima * 0.65
frequencia_85 = frequancia_maxima * 0.85
print ("Ao se exercitar para fortalecer o coração, você deve \n"
f"manter sua frequência cardíaca entre {frequencia_65:.0f} e {frequencia_85:.0f} batimentos por minuto")