import time

def cadastroCandidatos():
    candidatos = {}

    print("======================================")
    print("Bem-vindo ao cadastro de Candidatos")
    print("======================================")

    while True:
        try:
            nome = input("Digite o nome do candidato: ")
            num = int(input("Digite o número do candidato: "))
            partido = input("Digite o partido do candidato: ")
            
            candidatos[num] = {"nome": nome, "num": num, "partido": partido}
            print("Candidato cadastrado com sucesso!")

            if len(candidatos) >= 3:
                opcao = input("Deseja cadastrar outro candidato? [y/n]: ").lower()
                if opcao != "y":
                    print("Cadastro concluído com sucesso!")
                    time.sleep(1)
                    break
                    
        except ValueError:
            print("Erro ao tentar registrar. Verifique as informações inseridas e tente novamente!")

    print("\nLista de candidatos:")
    for numero, dados in candidatos.items():
        print(f"Nome: {dados['nome']}, Partido: {dados['partido']}, Número: {numero}")
        print("======================================")

    return candidatos

def urnaEleitoral(candidatos):
    votos = {"Branco": 0, "Nulo": 0}

    for numero in candidatos:
        votos[candidatos[numero]["nome"]] = 0

    print("\n======================================")
    print("Bem-vindo à Urna Eleitoral")
    print("======================================")
    time.sleep(1)

    while True:
        tentativa = input("\nDigite a senha de validação: ")
        if tentativa != "1234":
            print("Senha incorreta! Tente novamente.")
            continue

        print("\nAcesso liberado. Carregando...")
        time.sleep(1)

        print("\nOpções de voto:")
        for numero, dados in candidatos.items():
            print(f"{numero} - {dados['nome']} ({dados['partido']})")
        print("0 - Branco")
        print("9 - Nulo")

        try:
            voto = int(input("Digite o número correspondente ao seu voto: "))
        except ValueError:
            print("Entrada inválida! Tente novamente.")
            continue

        if voto == 0:
            votos["Branco"] += 1
        elif voto == 9:
            votos["Nulo"] += 1
        elif voto in candidatos:
            votos[candidatos[voto]["nome"]] += 1
        else:
            print("Opção inválida! Tente novamente.")
            continue

        continuar = input("Deseja registrar outro voto? (s/n): ").lower()
        if continuar != "s":
            break

    print("\nResultados da votação:")
    for candidato, quantidade in votos.items():
        print(f"{candidato}: {quantidade} votos")

    vencedor = None
    maior_votos = -1

    for candidato, quantidade in votos.items():
        if quantidade > maior_votos:
            maior_votos = quantidade
            vencedor = candidato

    print(f"\nO vencedor da eleição é: {vencedor}!")

# Chamando as funções
candidatos = cadastroCandidatos()
urnaEleitoral(candidatos)
