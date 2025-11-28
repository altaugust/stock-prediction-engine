import pandas as pd
import matplotlib.pyplot as plt

def analisar_dados(ticker):
    print(f"--- Analisando {ticker} ---")
    
    caminho_arquivo = f"data/{ticker}.csv"
    
    # LEITURA:
    # header=[0, 1] diz ao Pandas que as duas primeiras linhas são cabeçalho
    # index_col=0 diz que a primeira coluna (Date) é o índice temporal
    df = pd.read_csv(caminho_arquivo, header=[0, 1], index_col=0, parse_dates=True)
    
    # LIMPEZA (Flattening):
    # O dataframe está como df['Close']['PETR4.SA']. Vamos simplificar para df['Close']
    # Acessamos o nível 0 das colunas ('Close') e descartamos o nível do Ticker
    dados_fechamento = df['Close'][ticker]
    
    # ENGENHARIA DE DADOS (Feature Engineering):
    # Calcular a Média Móvel de 20 dias (tendência de curto prazo)
    media_movel = dados_fechamento.rolling(window=20).mean()
    
    # VISUALIZAÇÃO:
    plt.figure(figsize=(12, 6))
    
    # Plota o preço real (linha fina e azul)
    plt.plot(dados_fechamento, label='Preço Real', color='blue', alpha=0.5)
    
    # Plota a média móvel (linha grossa e vermelha)
    plt.plot(media_movel, label='Média Móvel (20 dias)', color='red', linewidth=2)
    
    plt.title(f"Análise Técnica: {ticker}")
    plt.xlabel("Data")
    plt.ylabel("Preço (R$)")
    plt.legend()
    plt.grid(True)
    
    # Salvar em vez de mostrar (Melhor para ambientes Linux/Server)
    nome_imagem = f"analise_{ticker}.png"
    plt.savefig(nome_imagem)
    print(f"Gráfico salvo com sucesso: {nome_imagem}")

if __name__ == "__main__":
    analisar_dados("PETR4.SA")
