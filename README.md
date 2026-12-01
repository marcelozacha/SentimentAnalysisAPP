## Sentiment Analysis App

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Latest-blue.svg)](https://streamlit.io/)
[![Sentiment Analysis](https://img.shields.io/badge/Sentiment%20Analysis-Ready-green.svg)]()

# 🧠 Sentiment Analysis App

Este projeto é um aplicativo web interativo desenvolvido com **Streamlit** para realizar a análise de sentimento de textos. Ele utiliza a biblioteca **TextBlob** para calcular a polaridade do sentimento (Positivo, Negativo ou Neutro) e exibe os resultados de forma visual e intuitiva. 


Não é a única forma de fazer, existem diversos tipos de modelos para analise de sentimentos e bibliotecas como spaCy, NLTK, HF Transformer, LLM (gemini, openAI, Antropic, llama etc...) ou JEV para fazer essa analise. Selecionar qual modelo vai usar depende de, seus objetivos e contexto, por exemplo, longos arquivos , textos grandes, idioma, girias, emojis, complexidade do texto, custos de infraestrutura, custos de API, latência entre outras coisas. 

Aqui temos um exemplo usando TextBlob, o objetivo não era a melhor analise de sentimento, mas explorar o uso do streamlit como interface usando a linguagem python.

Para analise de resenhas, produtos e sentimentos em redes sociais, recomendo utilizar modelos mais precisos e que incorporam maior complexidade e girias da língua portuguesas, o modelo textblob é em inglês.
ex.: BERTimbau, RoBERTa-pt, XLM-RoBERTa que atendem bem o português brasileiro ou modelo de fronteira com engenharia de prompt.

Caso não tenha uma GPU disponível ou apis a LeIA (Léxico para Inferência Adaptada) funciona, permite a análise de sentimento leve e rápida sem GPU,	uma adaptação do VADER para o português brasileiro, incluindo suporte a emojis, gírias e intensificadores.

Existem muitas outras alternativas, mas para o propósito deste projeto o TextBlob esta suficiente.


## ✨ Funcionalidades do App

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

O que dá pra fazer com ele:

• Análise de sentimento: calcula polaridade (de -1 a +1) e subjetividade (de 0 a 1).
• Tokenização e contagem: divide textos em palavras (.words) ou frases (.sentences) e calcula frequências (.word_counts).
• Etiquetagem gramatical (POS tagging) e sintagmas nominais: identifica classes gramaticais (.tags) e extrai sintagmas nominais (.noun_phrases).
• Morfologia e ortografia: aplica lematização, pluralização/singularização, n-grams e correção ortográfica (.correct() e .spellcheck()).
• Classificação simples: permite treinar classificadores básicos, como Naive Bayes e Decision Tree.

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