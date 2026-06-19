# adicao = 1 + 1
# subtracao = 2 - 1
# multiplicacao = 3 * 2
# divisao = 10 / 2
# media = (70 + 76 + 90) / 3
# elevado = 2 ** 3
# raiz_quadrada = 25 ** 0.5

#desafio

opcao = 0
while opcao != 7:
    print("=====escolha uma das operacoes a baixo=====")
    print("1-adicao")
    print("2-subtracao")
    print("3-multaplicacao")
    print("4-divisao")
    print("5-media")
    print("6-potenciacao")
    print("7-sair")
    opcao = int(input("escolha uma dos opcoes acima: "))
    print("-------------------------------------------")

    if opcao == 1:
        print("---ADICAO---")
        n1 = int(input("digite um numero: "))
        n2 = int(input("digite um numero: "))
        adi = n1 + n2
        print("adicao:" , adi)

    elif opcao == 2: 
        print("---SUBTRACAO---")
        n1 = int(input("digite um numero: "))
        n2 = int(input("digite um numero: "))
        sub = n1 - n2
        print("subtracao: " , sub)

    elif opcao == 3:
        print("---MULTIPLICACAO---")
        n1 = int(input("digite um numero: "))
        n2 = int(input("digite um numero: "))
        mul = n1 * n2
        print("multiplicacao: " , mul)

    elif opcao == 4:
        print("---DIVISAO---")
        n1 = int(input("digite um numero: "))
        n2 = int(input("digite um numero: "))
        div = n1 * n2
        print("divisao: " , div)

    elif opcao == 5:
        print("---MEDIA---")
        n1 = int(input("digite um numero: "))
        n2 = int(input("digite um numero: "))
        n3 = int(input("digite um numero: "))
        med = (n1 + n2 + n3) / 3
        print("media: " , med)

    elif opcao == 6:
        print("---POTENCIACAO---")
        n1 = int(input("digite um numero: "))
        n2 = int(input("digite um numero: "))
        pot = n1 ** n2
        print("potenciacao: " , pot)

print("programa encerrado!")