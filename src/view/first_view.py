#uma tela de visualização: apresentar infirmações ao usuário

def introduction_page() -> str:
  message = '''
        Sistema Musical

        * Cadastrar Música - 1
        * Criar Música - 2
        * Sair - 5

'''

  print(message)
  command = input("Comando:")

  return command
