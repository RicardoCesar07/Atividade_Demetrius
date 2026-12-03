import functions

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
                
                codigo_cliente = int(input("Codigo do cliente: "))
                if codigo_cliente not in sistema["clientes"]:
                        print("Cliente nao foi cadastrado.")
                        continue

                codigo_colaborador = int(input("Codigo do colaborador: "))
                if codigo_colaborador not in sistema["colaboradores"]:
                        print("Colaborador nao encontrado")
                        continue

                print("| Vehiculos disponiveis |")
                tem_disponivel = False
                for veiculo in sistema["veiculos"].values():
                        if veiculo["quantidade"] > 0:
                                tem_disponivel = True
                                print(f"{veiculo['codigo']} - {veiculo['marca']} {veiculo['modelo']} "
                                      f"| R$ {veiculo['valor_aluguel']:.2f}/dia "
                                      f"| Disponiveis: {veiculo['quantidade']}")

                if not tem_disponivel:
                        print("nenhum vehiculo disponivel no momento.")
                        continue

                codigo_veiculo = int(input("codigo do vehiculo escolhido: "))
                if codigo_veiculo not in sistema["veiculos"]:
                        print("vehiculo nao existe.")
                        continue
                if sistema["veiculos"][codigo_veiculo]["quantidade"] <= 0:
                        print("vehiculo nao tem estoque.")
                        continue

                dias = int(input("Quantidade de dias: "))
                if dias <= 0:
                        print("A quantidade de dias deve ser maior que zero.")
                        continue

                cliente = sistema["clientes"][codigo_cliente]
                colaborador = sistema["colaboradores"][codigo_colaborador]
                veiculo = sistema["veiculos"][codigo_veiculo]

                valor_unitario = veiculo["valor_aluguel"]
                calculo = functions.calcular_locacao(valor_unitario, dias)

                veiculo["quantidade"] -= 1

                numero = sistema["prox_locacao"]
                sistema["locacoes"][numero] = {

                        "numero": numero,
                        "cliente": cliente["nome"],
                        "colaborador": colaborador["nome"],
                        "codigo_veiculo": veiculo["codigo"],
                        "placa": veiculo["placa"],
                        "marca": veiculo["marca"],
                        "modelo": veiculo["modelo"],
                        "dias": dias,
                        "valor_unitario": valor_unitario,
                        "total_aluguel": calculo["total_aluguel"],
                        "seguro": calculo["seguro"],
                        "total_locacao": calculo["total_locacao"],
                        "percentual_desconto": calculo["percentual_desconto"],
                        "valor_desconto": calculo["valor_desconto"],
                        "total_final": calculo["total_final"],

                }
                sistema["prox_locacao"] += 1

                print("\n ****** COMPROVANTE DE LOCACAO ******")
                print(f"locacao n: {numero}")
                print(f"cliente: {cliente['nome']}")
                print(f"colaborador: {colaborador['nome']}")
                print(f"veiculo: {veiculo['marca']} {veiculo['modelo']} | Placa: {veiculo['placa']}")
                print(f"dias: {dias}")
                print(f"valor unitario (diaria): R$ {valor_unitario:.2f}")
                print(f"total do aluguel: R$ {calculo['total_aluguel']:.2f}")
                print(f"seguro (25%): R$ {calculo['seguro']:.2f}")
                print(f"total da locacao: R$ {calculo['total_locacao']:.2f}")
                if calculo["percentual_desconto"] > 0:
                        print(f"desconto ({calculo['percentual_desconto'] * 100:.0f}%): R$ {calculo['valor_desconto']:.2f}")
                        print(f"total com desconto: R$ {calculo['total_final']:.2f}")
                print("*************************************\n")
                
        elif opcao == "5":

                print("\n========== RELATORIO DA LOCADORA ==========")
                print("\n--- Veiculos disponiveis ---")
                encontrou_veiculo = False

                for veiculo in sistema["veiculos"].values():
                        if veiculo["quantidade"] > 0:
                          encontrou_veiculo = True
                        print(
                                f"Codigo: {veiculo['codigo']} | "
                                f"{veiculo['marca']} {veiculo['modelo']} | "
                                f"Placa: {veiculo['placa']} | "
                                f"Disponiveis: {veiculo['quantidade']} | "
                                f"Diaria: R$ {veiculo['valor_aluguel']:.2f}"
                        )

                if encontrou_veiculo == False:
                        print("Nenhum veiculo disponivel.")

                print("\n--- Veiculos locados ---")

                if sistema["locacoes"]:

                        print("\n--- Veiculos locados ---")

                        for locacao in sistema["locacoes"].values():
                                print(
                                        f"Locacao {locacao['numero']} | "
                                        f"{locacao['marca']} {locacao['modelo']} | "
                                        f"Placa: {locacao['placa']} | "
                                        f"Cliente: {locacao['cliente']} | "
                                        f"Colaborador: {locacao['colaborador']} | "
                                        f"Dias: {locacao['dias']} | "
                                        f"Total final: R$ {locacao['total_final']:.2f}"
                                )

                        total_locacoes = 0
                        total_seguros = 0
                        total_descontos = 0
                        total_final = 0

                        for locacao in sistema["locacoes"].values():
                                total_locacoes += locacao["total_locacao"]
                                total_seguros += locacao["seguro"]
                                total_descontos += locacao["valor_desconto"]
                                total_final += locacao["total_final"]

                        print("\n--- Totais ---")
                        print(f"Quantidade de locacoes: {len(sistema['locacoes'])}")
                        print(f"Valor total das locacoes (antes dos descontos): R$ {total_locacoes:.2f}")
                        print(f"Valor total dos seguros: R$ {total_seguros:.2f}")
                        print(f"Valor total dos descontos: R$ {total_descontos:.2f}")
                        print(f"Valor final das locacoes: R$ {total_final:.2f}")

                else:
                        print("\nO cliente nao alugou um veiculo.")

                print("===========================================\n")


        elif opcao == "0":
                executando = False
                print("Encerrando o sistema...")

        else:
                print("Opcao invalida.")