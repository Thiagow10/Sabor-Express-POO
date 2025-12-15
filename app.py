from modelos.restaurante import Restaurante #importando a classe Restaurante do arquivo restaurante.py

restaurante_praca = Restaurante('praça', 'gourmet')
restaurante_praca.receber_avaliacao('Thiago', 10)
restaurante_praca.receber_avaliacao('Ana', 8)
restaurante_praca.receber_avaliacao('Mariana', 5)

#restaurante_mexicano = Restaurante('mexican Food', 'Mexicana')
#restaurante_japones = Restaurante('japa', 'japonesa')

#restaurante_mexicano.alternar_estado()

def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()