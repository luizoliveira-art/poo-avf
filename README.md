# poo-avf

a execução retornará
AttributeError Traceback (most recent call last) /tmp/ipykernel_34168/3346250569.py in <cell line: 0>() 13 14 print('\n-------------------------------') ---> 15 locadora1 = Locadora('carro_4', 'locacao_1') 16 print(locadora1.Veiculo()) 17 locadora1.adicionar_veiculo('carro_6')

/tmp/ipykernel_34168/3344545275.py in init(self, Veiculo, Locacao) 5 self.Locacao = Locacao 6 ----> 7 if self.Veiculo.modelo not in lista_veiculos_disponiveis: 8 raise ValueError('veiculo indisponivel') 9

AttributeError: 'str' object has no attribute 'modelo'

esse erro é proposital, visto que se trata de um protótipo apenas.
