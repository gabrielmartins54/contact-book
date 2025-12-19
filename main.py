from agencia_classes import Contact, ContactBook
import time

agenda = ContactBook()

def menu():
    print(
        'Menu\n\n'
        '1 - Adicionar contato\n'
        '2 - Listar contatos\n'
        '3 - Buscar contato\n'
        '4 - Remover contato\n'
        '0 - Sair\n'
        )
    
def main():
    print("="*50)
    print("Sistema de Gerenciamento de Contatos")
    print("="*50 + "\n")

    while True:
        menu()
       
        try:
            opcao = int(input("Digite o número da opção que você deseja acessar: \n"))

            match opcao:
                case 1:
                    nome = input("Digite o nome do contato:\n")
                    telefone = int(input("Digite o telefone do contato:\n"))
                    email = input("Digite o email do contato:\n")

                    contactName = Contact(nome, telefone, email)
                    agenda.add_contact(contactName)
                    print("Voltando ao menu...\n")
                    time.sleep(3)
                case 2:
                    agenda.show_contacts()
                    input("Para voltar aperte enter\n")
                case 3:
                    escolha = 'sim'

                    while escolha == 'sim':
                        search = input("Digite o nome/número/email para procurar um contato:\n")
                        agenda.search_contacts(search)
                        escolha = input("Para voltar aperte enter\nSe quiser procurar outro contato, digite Sim\n").lower()
                        if escolha == '':
                            print("Voltando ao menu...\n")
                            time.sleep(3)
                            break
                        else:
                            print("Opção inválida")                      


                case 4:
                    contato = input("Digite o nome/número/email do contato que deseja remover:\n")
                    agenda.delete_contacts(contato)
                    print("Voltando ao menu...\n")
                    time.sleep(3)
                
                case 0:
                    print("Encerrando o programa...\n")
                    break
                    

                case _:
                    print("Opção inválida!")
                    menu()

        except ValueError:
            return "Digite um número válido"

if __name__ == '__main__':
    main()