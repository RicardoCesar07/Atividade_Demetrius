sistema = {

        "veiculos": {},
        "clientes": {},
        "colaboradores": {},
        "locacoes": {},
        "prox_locacao": 1,

}

sistema["veiculos"][1] = {
        
        "codigo": 1,
        "placa": "ABC-1111",
        "marca": "Fiat",
        "modelo": "Mobi",
        "quantidade": 2,
        "valor_aluguel": 120.0,

}

sistema["veiculos"][2] = {

        "codigo": 2,
        "placa": "DEF-2222",
        "marca": "Volkswagen",
        "modelo": "Polo",
        "quantidade": 1,
        "valor_aluguel": 150.0,

}

sistema["clientes"][1] = {"codigo": 1, "nome": "Guilherme"}
sistema["colaboradores"][1] = {"codigo": 1, "nome": "Lima"}

executando = True

while executando:   
        print("| - LOCADORA DE VEICULOS - |")
        print("1 - Cadastrar veiculos")
        print("2 - Cadastrar clente")
        print("3 - Cadastrar colaborador")
        print("4 - Realizar locacao")
        print("5 - Gerar relatorio")
        print("0 - Sair")
        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
                codigo = int(input("Codigo do veiculo: "))
                placa = input("Placa: ")
                marca = input("Marca: ")
                modelo = input("Modelo: ")
                quantidade = int(input("Quantidade: "))
                valor_aluguel = float(input("Valor do aluguel diario: "))

                sistema["veiculos"][codigo] = {

                        "codigo": codigo,
                        "placa": placa,
                        "marca": marca,
                        "modelo": modelo,
                        "quantidade": quantidade,
                        "valor_aluguel": valor_aluguel,

                }
                print("| Veiculo Cadastrado |")

        else:
            if opcao == "2":
                   codigo = int(input("Codigo do cliente: "))
                   nome = input("Nome do cliente: ")
                   sistema["Clientes"][codigo] = {"codigo": codigo, "nome": nome}
                   print("Cliente cadastrado com sucesso.")

            else:
                if opcao == "3":
                      codigo = int(input("Codigo do colaborador:  "))
                      nome = input("Nome do colaborador: ")
                      sistema["colaboradores"][codigo] = {"codigo": codigo, "nome": nome}
                      print("Colaborador cadastrador com sucesso.")

# Nao tenham medo de mudar o codigo antes disso aqui se estiver uma bosta, existe uma boa possibilidade de meu metodo ser ruim ou arcaico
            