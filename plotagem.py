# Grafico
import os
import matplotlib.pyplot as plt

def plotar_convergencia(historico, nome_arquivo="convergencia_avns_02.png"):
    os.makedirs("grafico", exist_ok=True)

    plt.figure()
    plt.plot(historico)
    plt.xlabel("Iteracoes")
    plt.ylabel("Custo da solucao")
    plt.title("Convergencia do AVNS")

    plt.tight_layout()
    plt.savefig(f"grafico/{nome_arquivo}")
    plt.close()