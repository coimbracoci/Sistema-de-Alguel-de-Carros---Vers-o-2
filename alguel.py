class Aluguel:
    def __init__(self, cliente, carro, dias_alugados):
        self.cliente = cliente
        self.carro = carro
        self.dias_alugados = dias_alugados
        self.aluguel_ativo = False
    def realizar_aluguel(self):
        if self.carro.disponivel == True:
            if self.dias_alugados > 0:
                if self.carro.valor_diaria > 0:
                    self.carro.disponivel = False
                    self.aluguel_ativo = True
                    return f"ALUGUEL REALIZADO! Está liberado o seu uso do carro."
                else:
                    return f"Valor inválido. Tente novamente."
            else:
                return f"Dias inválidos, tente novamente."
        else:
            return f"Desculpe, mas este veículo já está alugado."
    def calculo_valor(self):
        val = self.dias_alugados * self.carro.valor_diaria
        if self.dias_alugados >= 7:
            desc = (self.dias_alugados * self.carro.valor_diaria) * 0.1
            tot = val - desc
            return f"DESCONTO! Com os 10% de desconto, você pagará R${tot:.2f}."
        else:
            return f"Você pagará R${val:.2f}."
    def devolver_veiculo(self):
        if self.aluguel_ativo == True:
            self.aluguel_ativo = False
            self.carro.disponivel = True
            return f"Carro devolvido! Obrigado por confiar em nossos veículos."
        else:
            return f"Não há aluguel ativo em seu nome."
    def prorrogar_aluguel(self, dias):
        if self.aluguel_ativo == True:
            if dias > 0:
                self.dias_alugados += dias
                return f"ALUGUEL PRORROGADO! Agora seu prazo é de {self.dias_alugados} dias."
            else:
                return f"Dias inválidos. Tente novamente."
        else:
            return f"O aluguel não está ativo nesse momento."
    def resumo(self):
        return f"Nome Cliente: {self.cliente.nome_cliente} | Carro: {self.carro.modelo_carro} | Placa: {self.carro.placa_carro} | Dias alugados: {self.dias_alugados} dias. | Aluguel: {self.aluguel_ativo}."
