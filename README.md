# Protótipo AVNS - Otimização não linear

Este projeto apresenta um protótipo em python para um estudo de otimização não linear inspirado no artigo:

"The prize-collecting vehicle routing problem with single and multiple depots and non-linear cost"

# O contexto
O problema consiste em decidir, para um conjunto de de clientes, quais devem ser atendidos por frota própria e quais devem ser terceirizados. 
O custo de terceirização possui uma função não linear com descontos em degraus, tornando o problema não diferenciável.

# Proposta para solução
Em face da natureza combinatória do problema e da não linearidade da função de custo, um protótipo do algoritmo Adaptive Variable Neigborhoord Search(AVNS) foi desenvolvido. Este método explora heuristicamente distintas estruturas de vizinhança e incorpora um mecanismo de aceitação de soluções aprimoradas ao longo do processo iterativo, vizando a minimização do custo total.


# Implementação
O protótipo foi estruturado de forma modular:
'cost.py': função de custo não linear com descontos em degraus.
'avns_solver.py': implementação simplificada do avns.
'plot.py': geração do gráfico de convergenci.
'main.py': execução do experimento.

Ao executar o sistema, e gerado um gráfico a evolução do valor da função objetivo ao longo da iterações


## Execução

1. Ative o ambiente virtual
2. Instale as dependências:

# pip install -r requeriment
3. Execute

# main.py
O gráfico de convergencia será salvo na pasta `/grafico`.

Obs: 
    Este código foi desenvolvido em caráter "didático" com o objetivo de ilustrar o funcionamento 
do método AVNS e a influência de custos não lineares. Não sendo uma reprodução integrau dos experimentos computacionais do artigo. 