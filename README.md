# 📊 Calculadora Estatística com Numpy

Uma ferramenta de linha de comando (CLI) desenvolvida em Python para realizar cálculos estatísticos fundamentais de forma eficiente. O projeto utiliza a biblioteca **NumPy** para otimização de performance e diferenciação precisa entre métricas **Populacionais** e **Amostrais**.

## 🚀 Funcionalidades

* **Input Flexível:** Aceita listas de números inseridos pelo usuário (separados por vírgula).
* **Persistência em Tempo de Execução:** Mantém os dados na memória para permitir múltiplos cálculos sem necessidade de reinserção.
* **Cálculos de Tendência Central:**
    * Média
    * Mediana
    * Moda (Suporte a multimodalidade)
* **Cálculos de Dispersão (Amostral vs. Populacional):**
    * Desvio Padrão ($N$ e $N-1$)
    * Variância ($N$ e $N-1$)
* **Relatórios:** Opção para gerar um resumo completo de todas as métricas do dataset atual.

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **NumPy:** Para cálculos vetoriais de média, desvio padrão e variância.
* **Statistics:** Módulo nativo para cálculo de moda (multimode).
* **OS:** Para manipulação da interface do terminal (limpeza de tela).

## 📋 Pré-requisitos

Você precisará do Python instalado e da biblioteca NumPy.

```bash
pip install numpy