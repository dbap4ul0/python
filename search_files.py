import os

diretorio = r"C:\Users\paulo.souza\Downloads"  # Caminho da pasta
palavra_chave = "CX_CNTCT_RSN"

# 1. Listar todos os arquivos no diretório
try:
    arquivos = os.listdir(diretorio)

    for nome_arquivo in arquivos:
        # 2. Filtrar apenas arquivos que terminam com .txt
        if nome_arquivo.endswith(".log"):
            caminho_full = os.path.join(diretorio, nome_arquivo)

            try:
                with open(caminho_full, "r", encoding="utf-8") as arquivo:
                    conteudo = arquivo.read()

                    if palavra_chave in conteudo:
                        print(f"--- Encontrado no arquivo: {nome_arquivo} ---")
                        print(conteudo)
                        print("-" * 30)

            except Exception as e:
                print(f"Não foi possível ler o arquivo {nome_arquivo}: {e}")

except FileNotFoundError:
    print(f"Erro: A pasta '{diretorio}' não existe.")