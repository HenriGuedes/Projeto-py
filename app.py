import os
def nome_app():
    print ("🅸🅵🅾🅾🅳 🅵🅰🅻🆂🅸🅵🅸🅲🅰🅳🅾\n")
    
def opcoes():

    print  ("1. Cadastrar restaurante")
    print  ("2. listar restaurante")
    print  ("3. alternar estado do restaurante")
    print  ("4. sair \n")

def encerrar_app():
    input("digite qualquer tecla para voltar ao menu principal:")
    main()



def finalizando_app():
    os.system("cls")
    print("encerrando o app \n") 


def opcao_invalida():
    os.system("cls")
    print("está opção não existe \n")   
    encerrar_app()

def subtitulo(texto):
    os.system("cls")
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print

restaurante = [{"nome" : "japa são matheus", "categoria": "japonesa", "ativo": False},
               {"nome": "italianinho", "categoria":"italiano", "ativo": True}]


def restaurantes_registrado():
    """ essa função é responsavel por cadastrar um novo restaurante"""

    subtitulo("cadastro de novos restaurantes")
    local = input("Digite o restaurante que deseja cadastrar : \n")
    categoria = input(f"digite o nome da categoria do restaurante {local}: ")
    print(f"seu restaurante {local} foi cadastrado com sucesso!!(= \n")
    dados_do_restaurante = {"nome" : local , "categoria" : categoria , "ativo" : False }
    restaurante.append(dados_do_restaurante)
    encerrar_app()

def restaurantes_listados():
    """ está função é reponsavel para listar todos os restaurantres que foram cadastrados alem de nomear e mostar suas categorias"""
    subtitulo("seus restaurantes cadastrados foram :")
    print( f" {"Nome:".ljust(21)} | {"Categoria:".ljust(21)} | {"Status:"}")
    for restaurantes_registrado in restaurante: 
        nome_rest = restaurantes_registrado ["nome"]
        categoria_rest = restaurantes_registrado ["categoria"]
        ativo_rest = "ativado" if restaurantes_registrado ["ativo"] else "desativado"
        print(f"- {nome_rest.ljust(20)} | {categoria_rest.ljust(20)}  |  {ativo_rest}")
        
    encerrar_app()

def alternar_estado_do_restaurante():
    """ esta funçao esta responsavel por mudar a condição de true or false nos restaurastes em que a pessoa deseja tivar ou desativar"""
    subtitulo("alterando estado dos restaurantes: ")
    nome_restaurante = input("digite o nome do restaurante que deseja alternar o estado: ")
    restaurante_encontrado = False

    for  restaurante_registrado in restaurante :
        if nome_restaurante == restaurante_registrado ["nome"]:
            restaurante_encontrado = True
            restaurante_registrado["ativo"] = not restaurante_registrado["ativo"]
            mensagem = f" seu restaurante {nome_restaurante} foi registrado alterado com sucesso" if restaurante_registrado ["ativo"] else f"seu restaurante {nome_restaurante} foi desativado com sucesso"
            print(mensagem)
    if not restaurante_encontrado:
        print ("Esse restaurante não foi encontrado")




    encerrar_app()
    

def opcoes_escolhidas():
    try:
        opção_escolhida = int(input ("escolha uma opção"))

        print (f"Sua opção escolhida foi : {opção_escolhida}")

        if opção_escolhida == 1:
            restaurantes_registrado()

        elif opção_escolhida == 2:
            restaurantes_listados()

        elif opção_escolhida == 3:
            alternar_estado_do_restaurante()

        elif opção_escolhida == 4:
            finalizando_app()    

        else:
            opcao_invalida()
    except:
        opcao_invalida()

def main():
    os.system("cls")
    nome_app()
    opcoes()
    opcoes_escolhidas()
   

if __name__ == "__main__" :

        main()
        


