from src.view.first_view import introduction_page
from .constructor.song_register_constructor import song_register_process

def start() -> None:
  while True: # looping infinito

    #command = input() 
    # #input() - função específica do py parta que possa ser lido o que for inserido pelo teclado
    
    command = introduction_page() #chamando a função que está em first_view.py

    if command == '1': song_register_process()
    elif command == '2': print("Criando Playlist") #elseif
    elif command == '5': exit() #exit() função para fechar o projeto
    else: print("\n comando não encontrado, tente novamente! \n\n")