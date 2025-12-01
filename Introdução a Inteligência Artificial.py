#Desenvolva um programa em Python para calcular a média de notas de alunos em uma disciplina. 
# O programa deve solicitar ao usuário o número de alunos e, 
# em seguida, para cada aluno, pedir o nome e três notas. 
# Utilize um loop 'for' para iterar sobre os alunos e suas notas.
# Além disso, implemente uma estrutura condicional 
# para verificar se cada aluno foi aprovado ou reprovado,
# considerando que a média mínima para aprovação é 7.0. 
# Exiba o nome do aluno, 
# suas notas, 
# média e a 
# indicação de aprovação ou reprovação.
# Ao final, exiba a média geral da turma.

#local para armazenar as medias pra fazer o calculo dps
medias_da_turma = []

#Solicitando o numero de alunos
numero_de_alunos = int(input("Olá! Vamos calcular a média dos alunos da sua disciplina? Quantos alunos você quer cadastrar? "))

#loop in for
for i in range(numero_de_alunos):
    print(f"\nCadastro do aluno {i+1}")

    nome = input("Digite o nome do aluno: ")
    print(f"Vamos calcular a média de {nome}!")

    nota1 = float(input("Digite a nota 1: "))
    while nota1 < 0 or nota1 > 10:
        print("Digite um número válido.")
        nota1 = float(input("Digite a nota 1: "))

    nota2 = float(input("Digite a nota 2: "))
    while nota2 < 0 or nota2 > 10:
        print("Digite um número válido.")
        nota2 = float(input("Digite a nota 2: "))

    nota3 = float(input("Digite a nota 3: "))
    while nota3 < 0 or nota3 > 10:
        print("Digite um número válido.")
        nota3 = float(input("Digite a nota 3: "))

#calculo da média e status de aprovado
    soma = nota1 + nota2 + nota3
    media = soma / 3

    medias_da_turma.append(media)

    if media >= 7:
        status = "Aprovado"
    else:
        status = "Reprovado"

    print("\nResultado:")
    print(f"Aluno: {nome}")
    print(f"Notas: {nota1}, {nota2}, {nota3}")
    print(f"Média: {media:.2f}")
    print(f"Status: {status}")

#média da turma
media_geral = sum(medias_da_turma) / len(medias_da_turma)
print(f"\nA média geral da sua turma é de: {media_geral:.2f}!")