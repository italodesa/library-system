from banco_de_dados import *

class Book:
    
    """
    class that you create simulates a book in the library. 
    Its attributes are the information about the books.
    """

    def __init__(self, title, genre, author, quantity):
        self.title = title
        self.genre = genre
        self.author = author
        self.quantity = quantity

    def __repr__(self):
        return self.title

    
    def view_book(self):
    # Visualizar o livro/ exibir informações
        return f"titulo: {self.title}, genero: {self.genre}, autor: {self.author}, quantidade: {self.quantity}"


class Customer:

    """
    class that simulates a client of the library
    """

    def __init__(self, name):
        self.name = name
        self.mybooks = []


    def get_book(self):
    # Pegar o livro emprestado
        title = input("Digite o titulo do livro que você quer:")
        for book in all_books_registe:
            if book.title == title:
                self.mybooks.append(book)
                book.quantity -= 1
                if book.quantity <= 0:
                    all_books_registe.remove(book)
                    all_genders[book.genre].remove(book)
                return "livro retirado com sucesso"       
            
        return "Esse livro não está no estoque"
            
    def return_book(self,book):
        for i in self.mybooks:
            if book == i.title:
                self.mybooks.remove(i)
                if i not in all_genders[i.genre]:

                    all_genders[i.genre].append(book)
                    i.quantity += 1
                else:
                    i.quantity += 1
                return "Livro devolvido!"
            
        return "livro não encontrado na sua lista"
            
    def view_my_books(self):
        return self.mybooks





class Employee(Customer):

    """
    class that simulates a library employee
    """

    def __init__(self,name):
        super().__init__(name)


    def add_new_book(self):
    # Adicionar novos livros na prateleira
        title = input("Digite o titulo do livro: ")
        genre = input("Digite o genero do livro: ")
        author = input("Digite o autor do livro: ")
        quantity = int(input("Digite a quantidade adicionada: "))
        book = Book(title,genre,author,quantity)
        all_books_registe.append(book)

        if book.genre in all_genders.keys():
            all_genders[book.genre].append(book)
        else:
            all_genders[book.genre] = []
            all_genders[book.genre].append(book)


        
        


    
