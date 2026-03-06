from banco_de_dados import *
from classes import *

# interface inicial

while True:
    try:
        print(f"{'-' * 25} BLIBIOTECA SUS {'-' * 25}")
        print("[1] Funcionario \n[2] Cliente \n[3] Sair")
        acess = int(input(">>> "))

        #Escolhas do usuario
        match acess:
            case 1:
                name = input("Digite seu nome: ")
                employer = Employee(name)
                
                #Interface do funcionario
                while True:
                    print(f"{'-' * 25} Funcionario {employer.name} {'-' * 25}")
                    print("[1] Adicionar livros \n[2] Sair")
                    acess = int(input(">>> "))
                    match acess:
                        case 1:
                            employer.add_new_book()
                        case 2:
                            break
                

            case 2:
                name = input("Digite seu nome: ")
                costumer = Customer(name)

                # Interface do cliente
                while True:
                    print(f"{'-' * 25} Cliente {costumer.name} {'-' * 25}")
                    print("[1] Pegar um livro \n[2] Ver blibioteca \n[3] Ver meus livros \n[4] Devolver Livro \n[5] Sair")
                    acess = int(input(">>> "))
                    match acess:
                        case 1:
                            print(costumer.get_book())
                        case 2:
                            genders = list(all_genders.keys())
                            count = 0
                            for gender in genders:
                                print(f"{gender} [{count}]")
                                count += 1
                            print("Qual genero você gostaria de ver? (Escolha com base no numero)")
                            i = int(input(">>>"))
                            gender = genders[i]
                            if all_genders[gender] == []:
                                print("Atualmente não temos livros desse genero")
                            else:
                                print(all_genders[gender])

                            asw = input("Gostaria de ver as informações de algum livro? s/n")
                            asw = asw.lower()
                            if asw == 's':
                                count = 0
                                for book in all_genders[gender]:
                                    print(f"{book}[{count}]")
                                    count += 1
                                asw = int(input("Qual livro deseja ver (responda com o numero): "))
                                print(all_genders[gender][asw].view_book())

                                

                                
                            

                            
                        case 3:
                            print(costumer.view_my_books())

                        case 4:
                            book = input("informe o titulo do livro que você tem e deseja devolver: ")
                            print(costumer.return_book(book))

                        case 5:
                            break

                        case _:
                            print("Digite uma opção valida")
            
            


            case 3:
                break

            case _:
                print("Digite uma opção valida")
                
    except Exception:
        print("Aconteceu um erro")