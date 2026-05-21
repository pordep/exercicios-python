processos = ["extração", "limpeza", "carga"]

processos.append("validação")
processos.remove("limpeza")

while True:
    processo_buscado = input("Digite o processo (ou 'sair' para encerrar): ").lower().strip()

    if processo_buscado == "sair":
        break
    if processo_buscado in processos:
        print(f"Processo {processo_buscado} está na lista!")
    else:
        print("Processo não encontrado!")