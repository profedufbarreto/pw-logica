def situacao(nota):
    if nota >= 7:
        return "Aprovado"
    elif nota >= 5:
        return "Recuperação"
    else:
        return "Reprovado"


nome = input("Qual nome do aluno: ")
nota = float(input("Digite a nota: "))
print(f"O nome do aluno(a) é {nome} é a nota é: {nota}")
print(situacao(nota))