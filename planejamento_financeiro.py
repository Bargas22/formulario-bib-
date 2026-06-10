import csv


def coletar_entradas(pedir_meta=False):
    while True:
        try:
            inicial = float(input("Valor inicial (R$): "))
            aporte = float(input("Aporte mensal (R$): "))
            taxa = float(input("Taxa de juros mensal (%): ")) / 100
            if pedir_meta:
                meta = float(input("Meta financeira (R$): "))
                if meta <= inicial:
                    print("A meta deve ser maior que o valor inicial.")
                    continue
                return inicial, aporte, taxa, meta
            else:
                meses = int(input("Número de meses: "))
                if meses <= 0:
                    print("O número de meses deve ser positivo.")
                    continue
                return inicial, aporte, taxa, meses
        except ValueError:
            print("Entrada inválida. Digite apenas números.\n")


def simular_periodo(inicial, aporte, taxa, meses):
    saldo = inicial
    historico = []
    for mes in range(1, meses + 1):
        rendimento = saldo * taxa
        saldo = saldo + rendimento + aporte
        historico.append((mes, round(rendimento, 2), round(saldo, 2)))
        print(f"Mês {mes:>3} | Rendimento: R$ {rendimento:>10.2f} | Saldo: R$ {saldo:>12.2f}")
    return historico


def calcular_meta(inicial, aporte, taxa, meta):
    saldo = inicial
    historico = []
    mes = 0
    while saldo < meta:
        mes += 1
        rendimento = saldo * taxa
        saldo = saldo + rendimento + aporte
        historico.append((mes, round(rendimento, 2), round(saldo, 2)))
        print(f"Mês {mes:>3} | Rendimento: R$ {rendimento:>10.2f} | Saldo: R$ {saldo:>12.2f}")
    print(f"\nMeta de R$ {meta:.2f} atingida em {mes} meses!")
    return historico


def salvar_csv(historico, nome_arquivo):
    if not nome_arquivo.endswith(".csv"):
        nome_arquivo += ".csv"
    try:
        with open(nome_arquivo, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Mês", "Rendimento (R$)", "Saldo (R$)"])
            writer.writerows(historico)
        print(f"Dados salvos em '{nome_arquivo}'.")
    except OSError as e:
        print(f"Erro ao salvar arquivo: {e}")


def menu():
    historico = []
    while True:
        print("\n=== Planejamento Financeiro ===")
        print("1. Simulação por Período Fixo")
        print("2. Cálculo de Meta Financeira")
        print("3. Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            inicial, aporte, taxa, meses = coletar_entradas(pedir_meta=False)
            historico = simular_periodo(inicial, aporte, taxa, meses)

        elif opcao == "2":
            inicial, aporte, taxa, meta = coletar_entradas(pedir_meta=True)
            historico = calcular_meta(inicial, aporte, taxa, meta)

        elif opcao == "3":
            if historico:
                nome = input("Nome do arquivo para salvar os dados: ").strip()
                if nome:
                    salvar_csv(historico, nome)
            print("Encerrando. Até logo!")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
