from cliente import Cliente
from carro import Carro
from alguel import Aluguel
obj1 = Cliente('João das Nves', '283.272.282-99')
obj2 = Carro("Corsa", "EBC7U89", 35)
obj3 = Aluguel(obj1, obj2, 6)
print(obj3.realizar_aluguel())
print(obj3.prorrogar_aluguel(3))
print(obj3.devolver_veiculo())
print(obj3.calculo_valor())
print(obj3.resumo())