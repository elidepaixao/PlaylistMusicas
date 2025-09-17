from src.view.first_view import introduction_page

def start() -> None:
  while True: # looping infinito

    #command = input() 
    # #input() - função específica do py parta que possa ser lido o que for inserido pelo teclado
    
    command = introduction_page() #chamando a função que está em first_view.py
    if command == '1': print("Inserindo música")
    elif command == '2': print("Criando Playlist") #elseif
    elif command == '5': exit() #exit() função para fechar o projeto
    else: print("\n comando não encontrado, tente novamente! \n\n")