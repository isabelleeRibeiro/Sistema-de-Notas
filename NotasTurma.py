print("Seja bem vindo ao sistema de notas!")

alunos = []
notas = []

while True:

    adicionar = input("Deseja adicionar alunos (s/n)? ")

    if adicionar == "s":

        for i in range(10):

            nome = input(f"Digite o nome do {i+1}° aluno: ")

            alunos.append(nome)

        while True:

            r = input("Deseja adicionar notas (s/n)? ")

            if r == "s":

                procura = input("Qual o nome do aluno que deseja adicionar a nota? ")

                if procura in alunos:

                    for i in range(3):

                        nota = float(input(f"Digite a {i+1}° nota: "))

                        while nota < 0 or nota > 10:

                            print("Nota inválida!")

                            nota = float(input(f"Digite novamente a {i+1}° nota: "))

                        notas.append(nota)

                        print(f"Nota {nota} cadastrada com sucesso!")

                else:
                    print("Aluno não encontrado!")

            elif r == "n":

                print("Ok!")
                break

            else:
                print("Resposta não esperada.")

    elif adicionar == "n":

        print("Ok!")
        break

    else:
        print("Resposta não esperada.")