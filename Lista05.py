# Campus: São Gonçalo do Amarante
# Disciplina: Programação Aplicada a Engenharia
# Turma: Engenharia de Produção 1VN
# Professora: Camila Taumaturgo
# Ano: 2026
# Lista 05 – Programação em Python
# Conteúdo: Laço de repetição - For

opcao = -1

while opcao != 0:

    print("\n===== LISTA 05 =====")
    print("1 - Contagem de 1 até 1000")
    print("2 - Múltiplos de um número")
    print("3 - Média de 20 valores reais")
    print("4 - Maior, menor e média de 5 números")
    print("5 - Quantidade de dígitos")
    print("6 - Consumo de matéria-prima")
    print("7 - Números divisíveis por 4")
    print("8 - Contar dígito em um número")
    print("9 - Triângulo invertido de asteriscos")
    print("10 - Análise de vendas mensais")
    print("0 - Sair")

    opcao = int(input("Escolha uma opção: "))

    # 1
    if opcao == 1:
        for i in range(1, 1001):
            print(i, end=" ")
        print()

    # 2
    elif opcao == 2:
        n = int(input("Digite um número inteiro: "))

        for i in range(1, 11):
            print(n * i, end=" ")
        print()

    # 3
    elif opcao == 3:
        soma = 0

        for i in range(20):
            valor = float(input("Digite um valor real: "))
            soma += valor

        media = soma / 20
        print("Média =", media)

    # 4
    elif opcao == 4:
        numeros = []

        for i in range(5):
            num = float(input("Digite um número: "))
            numeros.append(num)

        maior = max(numeros)
        menor = min(numeros)
        media = sum(numeros) / 5

        print("Maior número:", maior)
        print("Menor número:", menor)
        print("Média:", media)

    # 5
    elif opcao == 5:
        numero = input("Digite um número inteiro positivo: ")

        contador = 0

        for digito in numero:
            contador += 1

        print("Quantidade de dígitos:", contador)

    # 6
    elif opcao == 6:
        total = 0
        maior_consumo = 0
        produto_maior = 0

        for i in range(1, 8):
            consumo = float(input(f"Consumo do produto {i} (kg): "))
            total += consumo

            if consumo > maior_consumo:
                maior_consumo = consumo
                produto_maior = i

        print("Consumo total:", total, "kg")
        print("Produto que consome mais:", produto_maior)
        print("Maior consumo:", maior_consumo, "kg")

    # 7
    elif opcao == 7:
        print("Digite 8 números:")

        for i in range(8):
            num = int(input())

            if num % 4 == 0:
                print(num, "é divisível por 4")

    # 8
    elif opcao == 8:
        numero = input("Digite o número: ")
        digito = input("Digite um dígito (0 a 9): ")

        contador = 0

        for i in numero:
            if i == digito:
                contador += 1

        print("O dígito aparece", contador, "vezes.")

    # 9
    elif opcao == 9:
        n = int(input("Digite o valor de n: "))

        for i in range(n, 0, -1):
            for j in range(i):
                print("*", end="")
            print()

    # 10
    elif opcao == 10:
        vendas = []
        total = 0

        for i in range(1, 7):
            valor = float(input(f"Venda do mês {i}: "))
            vendas.append(valor)
            total += valor

        media = total / 6
        acima_media = 0

        for venda in vendas:
            if venda > media:
                acima_media += 1

        print("Total de vendas:", total)
        print("Média mensal:", media)
        print("Meses acima da média:", acima_media)

    elif opcao == 0:
        print("Programa encerrado.")

    else:
        print("Opção inválida!")