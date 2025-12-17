# frota propria x terceirizao, custo

import random
from cost import calcular_custo

def mover_cliente(frota, terceirizados):
    nova_frota = frota.copy()
    nova_terceirizacao = terceirizados.copy()
    
    if random.random() < 0.5 and nova_frota:
        c = random.choice(nova_frota)
        nova_frota.remove(c)
        nova_terceirizacao.append(c)
    
    elif nova_terceirizacao:
        c = random.choice(nova_terceirizacao)
        nova_terceirizacao.remove(c)
        nova_frota.append(c)
        
    return nova_frota, nova_terceirizacao

def avns(frota, terceirizados, demanda, iteracoes=100):
    melhor_frota = frota
    melhor_terceirizacao = terceirizados
    melhor_custo = calcular_custo(frota,terceirizados,demanda)
    
    historico = [melhor_custo]
    
    for _ in range(iteracoes):
        nova_frota, nova_terceirizacao = mover_cliente(melhor_frota, melhor_terceirizacao)
        
        custo = calcular_custo(nova_frota, nova_terceirizacao, demanda)
        
        if custo < melhor_custo:
            melhor_frota = nova_frota
            melhor_terceirizacao = nova_terceirizacao
            melhor_custo = custo 

        historico.append(melhor_custo)
        
    return (melhor_frota, melhor_terceirizacao, historico)

        