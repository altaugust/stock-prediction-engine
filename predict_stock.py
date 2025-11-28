import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
import matplotlib.pyplot as plt

def prever_acao(ticker):
    print(f"--- Treinando IA para {ticker} ---")
    
    # 1. CARREGAR DADOS
    caminho = f"data/{ticker}.csv"
    df = pd.read_csv(caminho, header=[0, 1], index_col=0, parse_dates=True)
    
    # Simplifica o DataFrame pegando apenas as colunas do Ticker específico
    # xs = cross-section (corte transversal dos dados)
    df = df.xs(ticker, axis=1, level=1)
    
    # 2. ENGENHARIA DE FEATURES (Preparar o terreno)
    # Queremos prever o 'Close' de AMANHÃ.
    # Criamos uma coluna 'Target' que é o Close deslocado 1 dia para trás.
    df['Target'] = df['Close'].shift(-1)
    
    # Removemos a última linha (que não tem o "amanhã" para comparar)
    df = df.dropna()
    
    # Definimos quem explica (Features) e quem é explicado (Target)
    # Vamos usar Preço de Abertura, Máxima, Mínima e Fechamento de HOJE para prever o Fechamento de AMANHÃ
    features = ['Open', 'High', 'Low', 'Close']
    X = df[features]
    y = df['Target']
    
    # 3. DIVISÃO TREINO vs TESTE (Time Series Split)
    # Em finanças, NÃO podemos embaralhar os dados (o futuro não pode vazar pro passado).
    # Vamos treinar com tudo antes de 2024 e testar com 2024 em diante.
    data_corte = "2024-01-01"
    
    X_train = X[X.index < data_corte]
    X_test = X[X.index >= data_corte]
    
    y_train = y[y.index < data_corte]
    y_test = y[y.index >= data_corte]
    
    print(f"Treinando com {len(X_train)} dias. Testando com {len(X_test)} dias.")
    
    # 4. TREINAMENTO DO MODELO (O cérebro)
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # 5. PREVISÃO E AVALIAÇÃO
    previsoes = model.predict(X_test)
    
    # Calcular o erro médio (em Reais)
    erro = mean_absolute_error(y_test, previsoes)
    print(f"Erro Médio Absoluto (MAE): R$ {erro:.2f}")
    
    # 6. VISUALIZAÇÃO
    plt.figure(figsize=(12, 6))
    
    # Plota os dados reais de teste
    plt.plot(y_test.index, y_test, label='Preço Real', color='blue', alpha=0.6)
    
    # Plota o que a IA previu
    plt.plot(y_test.index, previsoes, label='Previsão da IA', color='orange', linestyle='--')
    
    plt.title(f"IA Prevendo {ticker} (2024-Presente)")
    plt.xlabel("Data")
    plt.ylabel("Preço de Fechamento (R$)")
    plt.legend()
    plt.grid(True)
    
    # Salvar resultado
    plt.savefig(f"previsao_{ticker}.png")
    print(f"Gráfico salvo: previsao_{ticker}.png")

if __name__ == "__main__":
    prever_acao("PETR4.SA")
