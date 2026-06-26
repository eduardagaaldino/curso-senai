nome = input("digite seu nome: ")
idade = int(input("digite sua idade: "))
serie = int(input("digite sua serie: "))
nota = float(input("digite sua nota:"))

if nome == "eduarda":
    print("reprovado/a!")

if nota >= 70 and serie == 2:
    print("aprovado/a!")

if idade < 18 and nota < 70:
    print("vá estudar!")

if nome == "moya" and idade == 22 and nota >= 90:
    print("sensacional!")

else:
    ("cansei e sexta!")