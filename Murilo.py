# Classe Livro
class Livro:
    def __init__(self, titulo, autor):
        # atributos privados
        self.__titulo = titulo
        self.__autor = autor

    # getters
    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor


# Classe Usuario
class Usuario:
    def __init__(self, nome, matricula):
        # atributos privados
        self.__nome = nome
        self.__matricula = matricula

    # getters
    def get_nome(self):
        return self.__nome

    def get_matricula(self):
        return self.__matricula



# Classe Emprestimo
class Emprestimo:
    def __init__(self, usuario, livro):
        # atributos privados
        self.__usuario = usuario
        self.__livro = livro
        self.__status = "Ativo"

    # método para mostrar recibo
    def exibir_recibo(self):
        print("========== RECIBO DE EMPRÉSTIMO ==========")
        print(f"Usuário: {self.__usuario.get_nome()}")
        print(f"Matrícula: {self.__usuario.get_matricula()}")
        print("------------------------------------------")
        print(f"Livro: {self.__livro.get_titulo()}")
        print(f"Autor: {self.__livro.get_autor()}")
        print("------------------------------------------")
        print(f"Status do Empréstimo: {self.__status}")
        print("==========================================")


# Funcionamento do Sistema

# criando usuário
usuario1 = Usuario("Murilo Gonzaga", "2026001")

# criando livro
livro1 = Livro("Dom Casmurro", "Machado de Assis")

# criando livro 
emprestimo1 = Emprestimo(usuario1, livro1)

emprestimo1.exibir_recibo()