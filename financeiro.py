import os

# FUNÇÕES

def limpar_tela():
    os.system("cls")   


def validar_numero(texto):
    """
    Tratamento de caracteres:
    Substitui vírgula por ponto e valida o número digitado
    """
    try:
        return float(texto.replace(",", "."))
    except ValueError:
        return None


def calcular_juros(valor, taxa, meses):
    """
    Função de juros compostos
    """
    return valor * (1 + taxa / 100) ** meses



# DADOS DO SISTEMA

# Lista: histórico de cálculos
historico = []

# Tupla: menu fixo
menu_opcoes = (
    "1 - Calcular Juros Compostos",
    "2 - Ver Histórico",
    "3 - Limpar Histórico",
    "4 - Sair"
)

# Dicionário: dados do último cálculo
ultimo_calculo = {}


# PROGRAMA PRINCIPAL

while True:
    limpar_tela()

    print("=================================")
    print("      SISTEMA FINANCEIRO")
    print("=================================\n")

    # Exibe menu usando FOR
    for item in menu_opcoes:
        print(item)

    opcao = input("\nEscolha uma opção: ")


    # CONDIÇÕES

    if opcao == "1":

        limpar_tela()
        print("=== CÁLCULO DE JUROS COMPOSTOS ===\n")

        valor = validar_numero(input("Digite o valor inicial: R$ "))
        taxa = validar_numero(input("Digite a taxa de juros (%): "))
        meses = validar_numero(input("Digite a quantidade de meses: "))

        # Tratamento de erro
        if valor is None or taxa is None or meses is None:
            print("\nErro: Digite somente números válidos!")
            input("\nPressione ENTER para continuar.")
            continue

        resultado = calcular_juros(valor, taxa, int(meses))

        # Armazena no dicionário
        ultimo_calculo = {
            "valor": valor,
            "taxa": taxa,
            "meses": meses,
            "resultado": resultado
        }

        # Guarda histórico na lista
        historico.append(ultimo_calculo)

        print("\nRESULTADO DO CÁLCULO")
        print(f"Valor inicial: R$ {valor:.2f}")
        print(f"Taxa: {taxa}%")
        print(f"Meses: {int(meses)}")
        print(f"Valor final: R$ {resultado:.2f}")

        input("\nPressione ENTER para continuar.")

    elif opcao == "2":

        limpar_tela()
        print("=== HISTÓRICO DE CÁLCULOS ===\n")

        if len(historico) == 0:
            print("Nenhum cálculo realizado ainda.")

        else:
            for i, calc in enumerate(historico):
                print(f"{i+1}º cálculo:")
                print(f" Valor inicial: R$ {calc['valor']:.2f}")
                print(f" Taxa: {calc['taxa']}%")
                print(f" Meses: {int(calc['meses'])}")
                print(f" Resultado: R$ {calc['resultado']:.2f}")
                print("-" * 30)

        input("\nPressione ENTER para continuar.")

    elif opcao == "3":

        historico.clear()
        print("\nHistórico apagado!")
        input("\nPressione ENTER para continuar.")

    elif opcao == "4":

        limpar_tela()
        print("Sistema encerrado.")
        break

    else:
        print("\nOpção inválida!")
        input("\nPressione ENTER para tentar novamente.")
