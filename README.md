# Stock Price Prediction Engine (B3) 📈

Pipeline de Engenharia de Dados e Machine Learning para previsão de ativos financeiros da B3 (Petrobras, Vale, etc.), desenvolvido com foco em performance e ambientes Linux.

## 🛠 Tecnologias Utilizadas

* **Linguagem:** Python 3.12
* **Bibliotecas:** Pandas, NumPy, Scikit-Learn, Yfinance
* **Ambiente:** Fedora Silverblue (Toolbox Container)
* **Editor:** Neovim (Configuração Lua via Terminal)

## 🚀 O que o projeto faz

1.  **Coleta de Dados:** Script automatizado que baixa o histórico de ações direto da API do Yahoo Finance.
2.  **Limpeza (ETL):** Tratamento de dados brutos (remoção de dias nulos, ajuste de splits).
3.  **Visualização:** Gera gráficos automáticos de Média Móvel para análise de tendência.
4.  **Inteligência Artificial:** Modelo de Regressão Linear que prevê o preço de fechamento com base no comportamento recente.
    * *Precisão Atual (MAE):* Margem de erro média de ~R$ 0.34 centavos.

## 📦 Como rodar no seu computador

```bash
# 1. Clone o repositório
git clone [https://github.com/SEU_USUARIO/stock-prediction-engine.git](https://github.com/SEU_USUARIO/stock-prediction-engine.git)
cd stock-prediction-engine

# 2. Crie o ambiente virtual
python3 -m venv venv
source venv/bin/activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute
python get_data.py      # Baixa os dados
python predict_stock.py # Gera a previsão
