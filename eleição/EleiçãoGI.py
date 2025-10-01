import time
from getpass import getpass

############# INICIALIZAÇÃO #############  
def bemVindo():
    print("======================================")
    print("Bem vindo ao Sistema de Eleições")
    print("======================================")
    time.sleep(1)

############# MENU #############
def navegacao():
    global opcao
    print("Selecione a opção desejada:")
    print("1 - Cadastro de Candidatos")
    print("2 - Urna Eleitoral")
    print("3 - Sair")
    try:
        opcao = int(input("Digite a opção desejada: "))
        if opcao == 1:
            print("carregando...")
            time.sleep(1)
            cadastroCandidatos()
            navegacao()
        elif opcao == 2:
            print("carregando...")
            time.sleep(1)
            urnaEleitoral()
        elif opcao == 3:
            print("Saindo...")
            time.sleep(1)
            print("Sistema Encerrado")
            return  
        else:
            print("Opção inválida. Tente novamente.\n")
            time.sleep(1)
            navegacao()
    except ValueError:
        print("Digite apenas números válidos.\n")
        navegacao()

############# CADASTRO DE CANDIDATOS #############
candidatos = {}
registro = True
votos = {}

def cadastroCandidatos():
    global registro, votos
    print("======================================")
    print("Bem vindo ao cadastro de Candidatos")
    print("======================================")
    print()

    while registro:
        try:
            nome = input("Digite o nome do candidato: ")
            num = int(input("Digite o número do candidato: "))
            partido = input("Digite o partido do candidato: ")

            if num in candidatos:
                print("Número já cadastrado para outro candidato. Tente outro.\n")
                continue

            candidatos[num] = {"nome": nome, "num": num, "partido": partido}
            print("Candidato cadastrado com sucesso!\n")

            if len(candidatos) >= 3:
                opcao = input("Deseja cadastrar outro candidato? [y/n]: ").lower()
                if opcao != "y":
                    registro = False
                    print("Cadastro concluído com sucesso!\n")
                    time.sleep(1)

        except ValueError:
            print("Erro: número inválido. Tente novamente!\n")

    for numero, dados in candidatos.items():
        print(f"Nome: {dados['nome']}, Partido: {dados['partido']}, Número: {numero}")
        print("======================================")

    # Criar o dicionário de votos após o cadastro
    votos = {codigo: 0 for codigo in candidatos}
    votos["branco"] = 0
    votos["nulo"] = 0
    print()

########### MOSTRAR CANDIDATOS ###########
def mostrar_candidados():
    print("Candidatos:")
    for codigo, dados in candidatos.items():
        print(f"{codigo} - {dados['nome']}")
    print("0 - Voto em branco\n")

############## GUARDAR VOTO ##########
def guardarVoto(codigo):
    try:
        codigoVoto = int(codigo)
    except ValueError:
        print("Código inválido.")
        return

    if codigoVoto in candidatos:
        votos[codigoVoto] += 1
        print(f"Voto computado para {candidatos[codigoVoto]['nome']}.")
    elif codigo == "0":
        votos["branco"] += 1
        print("Voto em branco computado.")
    else:
        votos["nulo"] += 1
        print("Voto nulo computado.")

############# VOTAÇÃO ################
def votacao():
    print()
    voto = input("Digite o número do candidato ou 0 para branco: ")
    guardarVoto(voto)
    time.sleep(1)

########### RESULTADO ###############
def exibirResultados():
    print("\n===== RESULTADO DA VOTAÇÃO =====\n")
    total_votos = sum(votos.values())
    votos_validos = total_votos - votos["branco"] - votos["nulo"]

    if total_votos == 0:
        print("Nenhum voto computado ainda.")
        return

    print(f"Total de votos: {total_votos}")
    print(f"Votos válidos: {votos_validos} ({(votos_validos / total_votos) * 100:.2f}%)\n")

    
    print("===== Votos em branco e nulos =====")
    print(f"Votos em branco: {votos['branco']} ({(votos['branco'] / total_votos) * 100:.2f}%)")
    print(f"Votos nulos: {votos['nulo']} ({(votos['nulo'] / total_votos) * 100:.2f}%)")
    print("======================================\n")

    print("Votação por candidato:")
    vencedor = None
    maior_votos = -1

    for codigo, dados in candidatos.items():
        qtd = votos.get(codigo, 0)
        percentual_total = (qtd / total_votos) * 100
        percentual_validos = (qtd / votos_validos) * 100 if votos_validos > 0 else 0
        print(f"{dados['nome']} ({dados['partido']}) - {qtd} votos - "
              f"{percentual_total:.1f}% do total, {percentual_validos:.1f}% dos válidos")

        if qtd > maior_votos:
            maior_votos = qtd
            vencedor = dados["nome"]

    print("\n======================================\n")

    if vencedor:
        print(f"O grande vencedor da eleição é {vencedor} com {maior_votos} votos!")
    else:
        print("Não há vencedor definido.")




############# URNA #############
def urnaEleitoral():
    print("======================================")
    print("Bem vindo à Urna Eleitoral")
    print("======================================\n")
    time.sleep(1)

    if not candidatos:
        print("Nenhum candidato cadastrado. Cadastre primeiro.")
        time.sleep(1)
        return navegacao()

    senha_votacao = getpass("Crie uma senha para validação: ")

    while True:
        tentativa = getpass("Digite a senha de validação ou 'sair' para encerrar a votação): ")
        
        if tentativa.lower() == "sair":
            print("Encerrando sessão de votação...\n")
            exibirResultados()
            break

        if tentativa == senha_votacao:
            print("Acesso liberado.\n")
            time.sleep(1)
            mostrar_candidados()
            votacao()
        else:
            print("Senha incorreta. Tente novamente.\n")








############# INÍCIO DO SISTEMA #############
print("Carregando...")
time.sleep(1)
bemVindo() 
time.sleep(1)
navegacao()
