from database.connection import conectar
from services.tasks import (
    criar_tarefa, listar_tarefas, atualizar_tarefa,
    remover_tarefa, adicionar_comentario
)

collection = conectar()


def menu():
    while True:
        print("\n===== MENU =====")
        print("1 - Criar tarefa")
        print("2 - Listar tarefas")
        print("3 - Atualizar tarefa")
        print("4 - Remover tarefa")
        print("5 - Adicionar comentário")
        print("6 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            title = input("Título: ")
            description = input("Descrição: ")
            criar_tarefa(collection, title, description)
            print("Tarefa criada!")

        elif opcao == "2":
            tarefas = listar_tarefas(collection)
            print("\n===== LISTA DE TAREFAS =====\n")
            for t in tarefas:
                print(f"ID: {t['_id']}")
                print(f"Título: {t['title']}")
                print(f"Descrição: {t['description']}")
                print(f"Status: {t['status']}")
                print(f"Criado em: {t['createdAt']}")
                print(
                    f"Tags: {', '.join(t['tags']) if t['tags'] else 'Nenhuma'}")
                print(f"Comentários: {len(t['comments'])} comentário(s)")
                print("-------------------------------")

        elif opcao == "3":
            id = input("ID da tarefa: ")
            status = input("Novo status: ")
            atualizar_tarefa(collection, id, status)

        elif opcao == "4":
            id = input("ID para remover: ")
            remover_tarefa(collection, id)

        elif opcao == "5":
            id = input("ID da tarefa: ")
            texto = input("Comentário: ")
            autor = input("Autor: ")
            adicionar_comentario(collection, id, texto, autor)

        elif opcao == "6":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")


menu()
