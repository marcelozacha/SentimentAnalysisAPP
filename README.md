## Sentiment Analysis App

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Latest-blue.svg)](https://streamlit.io/)
[![Sentiment Analysis](https://img.shields.io/badge/Sentiment%20Analysis-Ready-green.svg)]()

# 🧠 Sentiment Analysis App

Este projeto é um aplicativo web interativo desenvolvido com **Streamlit** para realizar a análise de sentimento de textos. Ele utiliza a biblioteca **TextBlob** para calcular a polaridade do sentimento (Positivo, Negativo ou Neutro) e exibe os resultados de forma visual e intuitiva. Não é a única forma de fazer existem diversos tipos de modelos para analise de sentimentos e os mais modernos podem chamar um LLM ou JEV para fazer essa analise, selecionar qual modelo vai usar depende de seus objetivos e contexto, por exemplo, longos arquivos , textos grandes, custos de infra estrutura, custos de API, latência entre outras coisas. Aqui é um exemplo usando TextBlob, o objetivo não era a melhor analise se sentimento mas explorar o uso do streamlit como interface usando a linguagem python.

## ✨ Funcionalidades

*   **Análise de Sentimento:** Recebe um texto e retorna o sentimento predominante (Positivo, Negativo, Neutro).
*   **Visualização de Resultados:** Exibe o sentimento e um score de confiança em cartões coloridos.
*   **Distribuição de Sentimentos:** Apresenta um gráfico de rosca (donut chart) mostrando a distribuição percentual de sentimentos em todo o histórico.
*   **Histórico:** Mantém um registro de todas as análises realizadas, permitindo a revisão dos resultados passados.
*   **Interface Amigável:** Utiliza o Streamlit para criar uma interface de usuário moderna e responsiva.

## 🚀 Como Usar

### Pré-requisitos

Certifique-se de ter o Python 3.9+ instalado.

### 1. Instalação de Dependências

Não esqueça de tere seu ambiente virtual criado primeiro.

uv init SentimentAnalysisAPP
cd SentimentAnalysisAPP
pyenv local 3.11.9
uv venv --python 3.11.9
.venv\Scripts\Activate


Instale todas as bibliotecas necessárias para o projeto:

```bash
pip install streamlit textblob pandas matplotlib

ou meu método preferido

uv add streamlit textblob pandas matplotlib
```

### 2. Download de Dados (TextBlob)

TextBlob é uma biblioteca open-source em Python voltada para processamento de linguagem natural (PLN) e análise de dados textuais, construída sobre NLTK e Pattern. 
Ela oferece uma API simples para tarefas comuns de NLP e prototipagem rápida.

O TextBlob requer o download de dados de processamento de linguagem natural. Execute o seguinte comando no seu terminal:

```bash
python -m textblob.download_corpora
```

### 3. Execução do Aplicativo

Execute o aplicativo Streamlit a partir do terminal no diretório do projeto:

```bash
streamlit run main.py
```

O aplicativo será aberto automaticamente no seu navegador padrão.

## 📚 Estrutura do Projeto

*   `main.py`: Contém toda a lógica do aplicativo Streamlit, incluindo a interface do usuário, a função de análise de sentimento e a lógica de exibição de gráficos e histórico.


## Resultado

![alt text](image.png)

---
> **Desenvolvido por Marcelo Lampe Zacharias**  
> *Engenheiro de Software & Arquiteto de Sistemas | Esp. em Inteligência Artificial Aplicada (UFPR) | Mestrando em Inteligência Computacional (UTFPR)*