from controllers.biblioteca_controller import BibliotecaController


class CLIView:

    def __init__(self):

        self.controller = BibliotecaController()

    def menu(self):

        print("\nSistema Biblioteca")
        print("1 - Adicionar Autor")
        print("2 - Buscar Autor")
        print("3 - Adicionar Livro")
        print("4 - Buscar Livro por Genero")
        print("0 - Sair")

    def executar(self):

        while True:

            self.menu()

            op = input("Escolha: ")

            if op == "1":

                nome = input("Nome: ")
                nac = input("Nacionalidade: ")
                gen = input("Genero: ")

                autor = self.controller.criar_autor(nome, nac, gen)

                print("Autor criado:", autor)

            elif op == "2":

                nome = input("Nome: ")

                autores = self.controller.buscar_autor_nome(nome)

                for a in autores:
                    print(a)

            elif op == "3":

                titulo = input("Titulo: ")
                autor_id = input("Autor ID: ")
                paginas = int(input("Paginas: "))
                genero = input("Genero: ")
                descricao = input("Descricao: ")

                livro = self.controller.criar_livro(
                    titulo,
                    autor_id,
                    paginas,
                    genero,
                    descricao
                )

                print(livro)

            elif op == "4":

                genero = input("Genero: ")

                livros = self.controller.buscar_livro_genero(genero)

                for l in livros:
                    print(l)

            elif op == "0":
                break