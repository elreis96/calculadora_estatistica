# funcoes.py Importa as bibliotecas necessárias
import numpy as np
import statistics
import datetime


def salvar_dados(valores):
    """
    Salva os dados fornecidos em um arquivo TXT.
    """

    # Prepara os dados para salvar
    media = calcular_media(valores)
    mediana = calcular_mediana(valores) 
    moda = calcular_moda(valores)
    desvio_padrao_pop = calcular_desvio_padrao_populacional(valores)
    desvio_padrao_amost = calcular_desvio_padrao_amostral(valores)
    variancia_pop = calcular_variancia_populacional(valores)
    variancia_amost = calcular_variancia_amostral(valores)
    
    with open("resultados_estatisticos.txt", 'a', encoding='utf-8') as arquivo:
        arquivo.write(f"Dados Estatísticos Gerados em {datetime.datetime.now()}\n")
        arquivo.write("------------------\n")
        arquivo.write(f"Valores: {valores}\n")
        arquivo.write(f"Média: {media}\n")
        arquivo.write(f"Mediana: {mediana}\n")
        arquivo.write(f"Moda: {moda}\n")
        arquivo.write(f"Desvio Padrão Populacional: {desvio_padrao_pop}\n")
        arquivo.write(f"Desvio Padrão Amostral: {desvio_padrao_amost}\n")
        arquivo.write(f"Variância Populacional: {variancia_pop}\n")
        arquivo.write(f"Variância Amostral: {variancia_amost}\n")
        arquivo.write("="*40 + "\n\n") # Linha divisória para o próximo
        
print("\nDados salvos em 'resultados_estatisticos.txt' com sucesso.")


# --- BLOCO DE FUNÇÕES ESTATÍSTICAS ---

# Função para calcular o desvio padrão populacional
def calcular_desvio_padrao_populacional(valores):
    # ddof=0 é populacional. Se quiser amostral, mude para ddof=1
    return np.std(valores, ddof=0) 

# Função para calcular o desvio padrão amostral
def calcular_desvio_padrao_amostral(valores):
    return np.std(valores, ddof=1)

# Função para calcular a variância populacional
def calcular_variancia_populacional(valores):
    return np.var(valores, ddof=0)

# Função para calcular a variância amostral
def calcular_variancia_amostral(valores):
    return np.var(valores, ddof=1)

# Função para calcular a média
def calcular_media(valores):
    return np.mean(valores)

# Função para calcular a mediana
def calcular_mediana(valores):
    return np.median(valores)

# Função para calcular a moda
def calcular_moda(valores):
    """
    Usa a biblioteca statistics para lidar com multimodalidade.
    Ex: [1, 1, 2, 2, 3] retorna [1, 2]
    """
    try:
        return statistics.multimode(valores)
    except statistics.StatisticsError:
        return "Nenhuma moda encontrada"

