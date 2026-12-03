PERCENTUAL_SEGURO = 0.25


def calcular_total_aluguel(valor_unitario, dias):
        return valor_unitario * dias


def calcular_seguro(total_aluguel):
        return total_aluguel * PERCENTUAL_SEGURO


def calcular_percentual_desconto(dias):
        if dias > 30:
                return 0.20
        elif dias > 15:
                return 0.10
        elif dias > 5:
                return 0.05
        else:
                return 0.0


def calcular_locacao(valor_unitario, dias):
        total_aluguel = calcular_total_aluguel(valor_unitario, dias)
        seguro = calcular_seguro(total_aluguel)
        total_locacao = total_aluguel + seguro
        percentual_desconto = calcular_percentual_desconto(dias)
        valor_desconto = total_locacao * percentual_desconto
        total_final = total_locacao - valor_desconto

        return {

                "total_aluguel": total_aluguel,
                "seguro": seguro,
                "total_locacao": total_locacao,
                "percentual_desconto": percentual_desconto,
                "valor_desconto": valor_desconto,
                "total_final": total_final,

        }