from orcamento import Orcamento


orcamento = Orcamento()
orcamento.calcular_aluguel()

import csv


class Imovel:
    def __init__(self, tipo):
        self.tipo = tipo
        self.valor = 0


class Orcamento:
    def __init__(self):
        self.valor_contrato = 2000

    def calcular_aluguel(self):
        print("===== IMOBILIÁRIA R.M =====")
        print("1 - Apartamento")
        print("2 - Casa")
        print("3 - Estúdio")

        opcao = input("Escolha o tipo de imóvel: ")

        if opcao == "1":
            imovel = Imovel("Apartamento")
            valor = 700

            quartos = int(input("Quantidade de quartos (1 ou 2): "))

            if quartos == 2:
                valor += 200

            garagem = input("Deseja vaga de garagem? (s/n): ").lower()

            if garagem == "s":
                valor += 300

            criancas = input("Possui crianças? (s/n): ").lower()

            if criancas == "n":
                desconto = valor * 0.05
                valor -= desconto

        elif opcao == "2":
            imovel = Imovel("Casa")
            valor = 900

            quartos = int(input("Quantidade de quartos (1 ou 2): "))

            if quartos == 2:
                valor += 250

            garagem = input("Deseja vaga de garagem? (s/n): ").lower()

            if garagem == "s":
                valor += 300

        elif opcao == "3":
            imovel = Imovel("Estúdio")
            valor = 1200

            estacionamento = input("Deseja vagas de estacionamento? (s/n): ").lower()

            if estacionamento == "s":
                valor += 250

                vagas_extras = int(input("Quantas vagas extras deseja adicionar? "))

                valor += vagas_extras * 60

        else:
            print("Opção inválida.")
            return

        parcelas_contrato = int(input("Em quantas parcelas deseja dividir o contrato? (máximo 5): "))

        if parcelas_contrato > 5:
            parcelas_contrato = 5

        valor_parcela_contrato = self.valor_contrato / parcelas_contrato

        print("\n===== ORÇAMENTO =====")
        print(f"Tipo do imóvel: {imovel.tipo}")
        print(f"Valor do aluguel mensal: R$ {valor:.2f}")
        print(f"Valor do contrato: R$ {self.valor_contrato:.2f}")
        print(f"Parcelas do contrato: {parcelas_contrato}x de R$ {valor_parcela_contrato:.2f}")

        gerar_csv = input("Deseja gerar arquivo CSV com as 12 parcelas? (s/n): ").lower()

        if gerar_csv == "s":
            self.exportar_csv(valor)

    def exportar_csv(self, valor_aluguel):
        with open("orcamento.csv", mode="w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)

            escritor.writerow(["Mês", "Valor do Aluguel"])

            for mes in range(1, 13):
                escritor.writerow([mes, f"R$ {valor_aluguel:.2f}"])

        print("Arquivo orcamento.csv gerado com sucesso!")


orcamento = Orcamento()
orcamento.calcular_aluguel()
