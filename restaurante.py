class restaurante:
    nome = ""
    categoria =""
    ativo = False
    
    
italiana = restaurante()
restaurante_praca = restaurante ()
restaurante_pizza = restaurante()
restaurante_praca.nome = "italiana"
restaurante_praca.categoria = "gourmet"


restaurantes = [ restaurante_praca, restaurante_pizza]


if restaurante_praca.ativo:
    print("restaurante ativo")
else:
    print("restaurante inativo")



