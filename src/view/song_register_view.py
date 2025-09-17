import os

class SongRegisterView:
    def registry_song_initial(self) -> dict:
        self.__clear() #limpa o terminal qunando registra a musica 
        print("Implementar Nova Musica \n\n")

        title = input("Digite o Titulo da Musica: ")
        artist = input("Digite o Artista da Musica: ")
        year = input("Digite o Ano da Musica: ")

        new_song_informations = {
            "title": title,
            "artist": artist,
            "year": year
        } 

        return new_song_informations
    
    def __clear(self):
        os.system("cls||clear")
    
    