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
        print("2 - Cadastrar cliente")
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

        elif opcao == "2":
                   codigo = int(input("Codigo do cliente: "))
                   nome = input("Nome do cliente: ")
                   sistema["clientes"][codigo] = {"codigo": codigo, "nome": nome}
                   print("Cliente cadastrado com sucesso.")

        elif opcao == "3":
                codigo = int(input("Codigo do colaborador: "))
                nome = input("Nome do colaborador: ")
                sistema["colaboradores"][codigo] = {"codigo": codigo, "nome": nome}
                print("Colaborador cadastrado com sucesso.")

        elif opcao == "4":
                # pedir o codigo do cliente e verificar se existe em sistema["clientes"]
                # pedir o codigo do colaborador e verificar se existe em sistema["colaboradores"]
                # mostrar os veiculos com quantidade > 0 e pedir o codigo do escolhido
                # pedir a quantidade de dias
                # calcular: total_aluguel, seguro (25%), total_locacao
                # descontos: > 30 dias = 20%, > 15 dias = 10%, > 5 dias = 5%
                # diminuir a quantidade do veiculo em 1
                # salvar a locacao em sistema["locacoes"][sistema["prox_locacao"]]
                # imprimir o comprovante
                # somar 1 em sistema["prox_locacao"]
                pass

        elif opcao == "5":
                # listar veiculos disponiveis (quantidade > 0)
                # listar veiculos locados (percorrer sistema["locacoes"])
                # listar dados de todos os clientes
                # somar: total de locacoes, total de seguros, valor final com descontos
                # imprimir tudo
                pass

        elif opcao == "0":
                executando = False
                print("Encerrando o sistema...")

        else:
                print("Opcao invalida.")




