from modelos.avaliacao import Avaliacao

class Restaurante: 
    restaurantes = []

    def __init__(self, nome, categoria):
        self._nome = nome.title() #Primeira letra maiuscula
        self.categoria = categoria.upper() #Todas as letras em maiusculo
        self._ativo = False
        self._avaliacao = []
        Restaurante.restaurantes.append(self) #adicionando restaurante na lista


    def __str__(self):
        return f'{self._nome} | {self.categoria}'
    
    @classmethod #metodo da classe
    def listar_restaurantes(cls): #criando metodo proprio
        print(f'{'NOME DO RESTAURANTE'.ljust(25)} | {'CATEGORIA'.ljust(25)} | {'AVALIAÇÃO'.ljust(25)} | {'STATUS'}')
        for restaurante in cls.restaurantes:
            print(f'{restaurante._nome.ljust(25)} | {restaurante.categoria.ljust(25)} | {str(restaurante.media_avaliacoes).ljust(25)} | {restaurante.ativo}')

    @property 
    def ativo(self):
        return '☒' if self._ativo else '☐'

    def alternar_estado(self):
        self._ativo = not self._ativo #inverter de False pra True

    def receber_avaliacao(self, cliente, nota):
        if nota < 0 and nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self._avaliacao.append(avaliacao)

    @property
    def media_avaliacoes(self):
        if not self._avaliacao: #Se não tiver nenhuma avaliação
            return '-'
        soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao) #Pega a QUANTIDADE de notas do arquivo avaliacao.py e soma.
        quantidade_de_notas = len(self._avaliacao)
        media = round(soma_das_notas / quantidade_de_notas, 1) #round é utilizado pra determinar as casas decimais.
        return media