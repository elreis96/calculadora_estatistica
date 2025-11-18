# Calculadora de Estatísticas: Desvio Padrão, Média, Moda, Mediana e Variância

import os
from funcoes import *

def limpar_tela():
    """Limpa o terminal (funciona em Windows, Mac e Linux)."""
    os.system('cls' if os.name == 'nt' else 'clear')

def menu_principal():
    print("\nCalculadora de Estatísticas: Desvio Padrão Populacional, Desvio Padrão Amostral, Variância Populacional, Variância Amostral, Média, Mediana e Moda")
    print("Escolha uma opção:")
    print("1. Calcular Desvio Padrão Populacional")
    print("2. Calcular Desvio Padrão Amostral")
    print("3. Calcular Variância Populacional")
    print("4. Calcular Variância Amostral")
    print("5. Calcular Média")
    print("6. Calcular Mediana")
    print("7. Calcular Moda")
    print("8. Sair")
    
if __name__ == "__main__":
    
    while True:
        limpar_tela()
        menu_principal()
        escolha = input("Digite o número da opção desejada: ")

        if escolha == '8':
            print("Saindo da calculadora. Até mais!")
            break

        valores_input = input("Digite uma lista de números separados por vírgula: ")
        try:
            valores = [float(x.strip()) for x in valores_input.split(',')]
        except ValueError:
            print("Entrada inválida. Certifique-se de digitar apenas números separados por vírgula.")
            input("Pressione Enter para continuar...")
            continue

        try:
            if escolha == '1':
                resultado = calcular_desvio_padrao_populacional(valores)
                print(f"Desvio Padrão Populacional é de: {resultado}")
            elif escolha == '2':
                resultado = calcular_desvio_padrao_amostral(valores)
                print(f"Desvio Padrão Amostral é de: {resultado}")
            elif escolha == '3':
                resultado = calcular_variancia_populacional(valores)
                print(f"Variância Populacional é de: {resultado}")
            elif escolha == '4':
                resultado = calcular_variancia_amostral(valores)
                print(f"Variância Amostral é de: {resultado}")
            elif escolha == '5':
                resultado = calcular_media(valores)
                print(f"Média é de: {resultado}")
            elif escolha == '6':
                resultado = calcular_mediana(valores)
                print(f"Mediana é de: {resultado}")
            elif escolha == '7':
                resultado = calcular_moda(valores)
                print(f"Moda é de: {resultado}")
            else:
                print("Opção inválida. Tente novamente.")
                
            salvar_dados(valores)
            
        except ValueError as e:
            print(f"Erro: {e}")

        input("Pressione Enter para continuar...")