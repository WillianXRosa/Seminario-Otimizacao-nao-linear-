
## Calculando o custo da frota, custo terceirizado e o desconto não linear

def desconto(volume):
    if volume < 10:
        return 0.0
    elif volume < 20:
        return 0.1
    else:
        return 0.2
    
def calcular_custo(frota, terceirizados, demanda):
    custo_frota = sum(demanda[c] for c in frota)
    volume_terceirizado = sum(demanda[c] for c in terceirizados)
    custo_terceiro = volume_terceirizado * 2   
    return custo_frota + custo_terceiro * (1 - desconto(volume_terceirizado))


    