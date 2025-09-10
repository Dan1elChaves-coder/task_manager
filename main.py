from tasks import add_task, list_tasks, complete_task, remove_task

def menu():
    while True:
        print("\n===== Gerenciador de Tarefas =====")
        print("1. Listar tarefas")
        print("2. Adicionar tarefa")
        print("3. Marcar tarefa como concluída")
        print("4. Remover tarefa")
        print("5. Sair")
        choice = input("Escolha uma opção: ")

        if choice == "1":
            list_tasks()
        elif choice == "2":
            task_name = input("Digite o nome da tarefa: ")
            add_task(task_name)
            print("Tarefa adicionada!")
        elif choice == "3":
            list_tasks()
            index = int(input("Digite o número da tarefa para concluir: ")) - 1
            complete_task(index)
            print("Tarefa concluída!")
        elif choice == "4":
            list_tasks()
            index = int(input("Digite o número da tarefa para remover: ")) - 1
            remove_task(index)
            print("Tarefa removida!")
        elif choice == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()