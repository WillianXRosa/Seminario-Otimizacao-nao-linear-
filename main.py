import random
import time
from avns_solver import avns
from plotagem import plotar_convergencia

#-----------------------------------
# Dados do problema
#-----------------------------------
NUM_CLIENTES = 20
clientes = list(range(NUM_CLIENTES))

demanda = {i: random.randint(1, 5) for i in clientes}

random.shuffle(clientes)
frota_inicial = clientes[:5]
terceirizacao_inicial = clientes[5:]

#----------------------------------
# Executando o AVNS
#----------------------------------
inicio = time.perf_counter()

frota, terceizados, historico = avns(frota_inicial, terceirizacao_inicial, demanda, iteracoes=150)

fim = time.perf_counter()
tempo_execucao = fim - inicio

#---------------------------------
# Gerar o Gráfico
#---------------------------------

plotar_convergencia(historico)

print("Execucao finalizada")
print("Clientes atendidos:", NUM_CLIENTES)
print("Frota propria:", frota)
print("Terceirizados:", terceizados)
print("Salvando grafico como convergencia_avns_02.png")
print(f"Tempo de execucao: {tempo_execucao:.4f} segundos")
