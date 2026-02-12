from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato
from modelos.cardapio.sobremesa import Sobremesa

restaurante_praca = Restaurante("Praca", "Gourmet")
bebida_suco = Bebida("Suco de Melancia", 5.0, "grande")
prato_paozinho = Prato("Paozinho", 2.0, "O melhor pao da cidade")

bebida_suco.aplicar_desconto()
prato_paozinho.aplicar_desconto()

restaurante_praca.adicionar_bebida(bebida_suco)
restaurante_praca.adicionar_prato(prato_paozinho)

sorvete_chocolate = Sobremesa("Sorvete Chocolate", 10.0, "Sorvete", "20Ml", "Ice Cream")
sorvete_chocolate.aplicar_desconto()
restaurante_praca.adicionar_cardapio(sorvete_chocolate)

def main():
    restaurante_praca.exibir_cardapio()

if __name__ == '__main__':
    main()