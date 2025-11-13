class Musica():
    def __init__(self, nome, ano_lancamento, cantor) -> None:
        self.nome = nome
        self.ano_lancamento = ano_lancamento
        self.cantor = cantor

    def apresentar(self):
        return f"Sou do genero Música! Musica aleatoria, nome: {self.nome}, ano: {self.ano_lancamento}, cantor: {self.cantor}"

class MPB(Musica):
    def __init__(self, nome=None, ano_lancamento=None, cantor=None, album=None):
       if nome is None:
            nome = input("Digite o nome de uma musica do genero MPB!: ")
       if ano_lancamento is None:
            ano_lancamento = input("Digite o ano de lançamento dessa música: ")
       if cantor is None:
            cantor = input("Digite o nome do artista desta música: ")
       if album is None:
            album = input("Digite a que album pertence: ")

       super().__init__(nome, ano_lancamento, cantor)
       self.album = album

    def apresentar2(self) -> str:
        return f"O nome da música é {self.nome}, seu ano de lançamento {self.ano_lancamento}, seu cantor é {self.cantor} e ele pertence ao album: {self.album}"
    def apresentar(self):
        return f"Sou do genero Música!"
    
class Pop(Musica):
    def __init__(self, nome=None, ano_lancamento=None, cantor=None):
       if nome is None:
            nome = input("Digite o nome de uma musica do genero POP!: ")
       if ano_lancamento is None:
            ano_lancamento = input("Digite o ano de lançamento dessa música: ")
       if cantor is None:
            cantor = input("Digite o nome do artista desta música: ")

       super().__init__(nome, ano_lancamento, cantor)

    def apresentar3(self) -> str:
        return f"O nome da música é {self.nome}, seu ano de lançamento {self.ano_lancamento} e seu cantor é {self.cantor}"
    def apresentar(self):
        return f"Sou do genero Música!"
    
def main():
    musicageral = Musica("JUST LOVE", "2025", "Xamã")
    print(musicageral.apresentar())

    musica1 = MPB()
    print(musica1.apresentar2())
    print(musicageral.apresentar())

    musica2 = Pop()
    print(musica2.apresentar3())
    print(musicageral.apresentar())

  
if __name__ == "__main__":
    main()  
    

