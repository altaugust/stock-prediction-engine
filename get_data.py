import yfinance as yf
import pandas as pd
import os

def baixar_dados(ticker, periodo="5y"):
    """
    Baixa dados históricos de uma ação e salva em CSV.
    """
    print(f"--- Iniciando download para {ticker} ---")
    
    # Baixa os dados direto do Yahoo Finance
    # auto_adjust=True já corrige dividendos e splits (importante!)
    dados = yf.download(ticker, period=periodo, auto_adjust=True)
    
    if dados.empty:
        print(f"ERRO: Nenhum dado encontrado para {ticker}. Verifique o símbolo.")
        return

    # Cria uma pasta 'data' se não existir, para organizar
    if not os.path.exists("data"):
        os.makedirs("data")

    # Nome do arquivo
    caminho_arquivo = f"data/{ticker}.csv"
    
    # Salva em CSV
    dados.to_csv(caminho_arquivo)
    print(f"Sucesso! Dados de {len(dados)} dias salvos em: {caminho_arquivo}")
    
    # Mostra as primeiras 5 linhas para a gente conferir
    print("\nPrimeiras 5 linhas:")
    print(dados.head())

if __name__ == "__main__":
    # Vamos testar com a Petrobras (PETR4.SA)
    # Se quiser testar Apple, mude para "AAPL"
    baixar_dados("PETR4.SA")
