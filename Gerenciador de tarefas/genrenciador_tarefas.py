
def menu():
    print("1. Adicionar tarefa ")
    print("2. Visualizar tarefas ")
    print("3. Remover tarefa")
    print("4. Sair")

def adicionar_tarefa(lista):
    tarefa_nova = input("Digite a tarefa: ")
    lista.append(tarefa_nova)
    print("Tarefa adicionada!")

def vizualizar_tarefas(lista):
    if lista:
        for i,j in enumerate(lista,1):
            print(f"{i} - {j}\n")
    else:
        print("Nenhuma tarefa cadastrada!\n")

def remover_tarefa(lista):
    try:
        tarefa_apagada = int(input("Digite o número da tarefa a ser removida: ")) - 1
        removida = lista.pop(tarefa_apagada)
    except ValueError as e:
        print(f"{e}")



lista = []
while True:
    menu()
    match int(input("Escolha uma opção:")):
        case 1:
            adicionar_tarefa(lista)
        case 2:
            vizualizar_tarefas(lista)
        case 3:
            remover_tarefa(lista)
        case 4:
            print("Saindo do gerenciador de tarefas. Até mais!")
            break
        case _:
            print("Erro: Opção inválida! Escolha uma opção entre 1 e 4.")
            continue


