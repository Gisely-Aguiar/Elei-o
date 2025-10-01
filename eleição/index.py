import selecao
import time

print("carregando...")
time.sleep(1)

def bemVindo():
    
    print("======================================")
    print("Bem vindo ao Sistema de Eleições")
    print("======================================")
    time.sleep(1)

def navegacao():
    global opcao
    print ("Selecione a opção desejada:")
    print("1 - Cadastro de Candidatos")
    print("2 - Sair")
    opcao = int(input("Digite a opção desejada: "))
    return opcao

bemVindo(), navegacao()
time.sleep(1)

if opcao == 1:
    print("carregando...")
    time.sleep(1)
    selecao.cadastroCandidatos()
    selecao.urnaEleitoral()
elif opcao == 2:
    print("Saindo...")
    time.sleep(1)
    print("Sistema Encerrado")  
else:
    print("Opção inválida. Tente novamente.")
    time.sleep(1)
    navegacao()
    print(" ")