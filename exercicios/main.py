from carro import Carro
from moto import Moto

carro1 = Carro("Toyota", "Corolla", 4)
carro2 = Carro("Honda", "Civic", 2)
carro3 = Carro("Ford", "Fusion", 4)

# 9- Exiba as Informações: Para cada instância, imprima no console as informações utilizando o método __str__.

print(f"Carro 1: {carro1._marca} {carro1._modelo}, Cor: {carro1._cor}")
print(f"Carro 2: {carro2._marca} {carro2._modelo}, Cor: {carro2._cor}")
print(f"Carro 3: {carro3._marca} {carro3._modelo}, Cor: {carro3._cor}")

carro1.ligar()