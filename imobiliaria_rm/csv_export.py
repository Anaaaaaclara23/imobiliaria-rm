import csv


def exportar_csv(tipo_imovel, valor_aluguel, valor_contrato, parcelas_contrato, valor_parcela_contrato):
    with open("orcamento.csv", mode="w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)

        escritor.writerow([
            "Mês",
            "Tipo do Imóvel",
            "Valor do Aluguel",
            "Valor do Contrato",
            "Parcelas do Contrato",
            "Valor da Parcela do Contrato"
        ])

        for mes in range(1, 13):
            escritor.writerow([
                mes,
                tipo_imovel,
                f"R$ {valor_aluguel:.2f}",
                f"R$ {valor_contrato:.2f}",
                parcelas_contrato,
                f"R$ {valor_parcela_contrato:.2f}"
            ])

    print("Arquivo orcamento.csv gerado com sucesso!")
