import os

ARQUIVO_DADOS = "faturamento.txt"

def inicializar_arquivo():
    if not os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, "w", encoding="utf-8") as f:
            f.write("Tipo,Descricao,Valor\n")

def registrar_transacao(tipo, descricao, valor):
    inicializar_arquivo()
    with open(ARQUIVO_DADOS, "a", encoding="utf-8") as f:
        f.write(f"{tipo},{descricao},{valor:.2f}\n")
    print(f"\n✅ {tipo} de R$ {valor:.2f} registrado com sucesso!")