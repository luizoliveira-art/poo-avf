lista_veiculo = []
lista_veiculos_disponiveis = []

class Veiculo:
    def __init__(self, modelo, valor_diaria, disponivel):
        self.modelo = modelo
        self.valor_diaria = valor_diaria
        self.disponivel = disponivel
        if self.valor_diaria <= 0:
            raise ValueError("O valor da diária deve ser maior que zero.")

        if self not in lista_veiculo:
            lista_veiculo.append(self)

    def calcular_valor_locacao(self, dias):
        if dias <= 0:
            raise ValueError("O número de dias deve ser maior que zero.")
        return (f'valor_diaria * dias = {self.valor_diaria * dias}')

veiculo1 = Veiculo('veiculo_1', 100, 'False')
print(veiculo1.calcular_valor_locacao(5))

veiculo2 = Veiculo('veiculo_2', 200, 'True')
print(veiculo2.calcular_valor_locacao(6))

veiculo3 = Veiculo('veiculo_3', 300, 'False')
print(veiculo3.calcular_valor_locacao(7))

veiculo4 = Veiculo('veiculo_4', 400, 'True')
print(veiculo4.calcular_valor_locacao(8))

lista_veiculos_disponiveis.clear()
for item in lista_veiculo:
    if item.disponivel == 'True':
        lista_veiculos_disponiveis.append(item)

print("\n--- Lista de veículos ---")
for item in lista_veiculo:
    print(f"Modelo: {item.modelo}, Valor Diária: {item.valor_diaria}, Disponível: {item.disponivel}")

print("\n--- Veículos disponíveis ---")
for item in lista_veiculos_disponiveis:
    print(f"Modelo: {item.modelo}, Valor Diária: {item.valor_diaria}, Disponível: {item.disponivel}")

lista_carros = []

class Carro(Veiculo):
    def __init__(self, modelo, valor_diaria, disponivel, portas):
        super().__init__(modelo, valor_diaria, disponivel)
        self.portas = portas
        if self.portas <= 0:
            raise ValueError("O número de portas deve ser maior que zero.")

        if self not in lista_carros:
            lista_carros.append(self)

    def calcular_valor_locacao_carro(self, dias):
      self.dias = dias
      print(f' + 50 = {((self.valor_diaria * self.dias) + 50)}')

carro1 = Carro('carro_1', 100, 'False', 4)
print(carro1.calcular_valor_locacao_carro(2))

carro2 = Carro('carro_2', 200, 'True', 2)
print(carro2.calcular_valor_locacao_carro(6))

carro3 = Carro('carro_3', 300, 'False', 4)
print(carro3.calcular_valor_locacao_carro(7))

carro4 = Carro('carro_4', 400, 'True', 2)
print(carro4.calcular_valor_locacao_carro(8))

print("\n--- Lista de carros ---")
for carro in lista_carros:
    print(f"Modelo: {carro.modelo}, Portas: {carro.portas}, Valor Diária: {carro.valor_diaria}, Disponível: {carro.disponivel}")

for carro in lista_carros:
    if carro.disponivel == 'True':
        if carro not in lista_veiculos_disponiveis:
            lista_veiculos_disponiveis.append(carro)

print("\n--- Veículos disponíveis ---")
for item in lista_veiculos_disponiveis:
    print(f"Modelo: {item.modelo}, Valor Diária: {item.valor_diaria}, Disponível: {item.disponivel}")

lista_motos = []
class Moto(Veiculo):
  def __init__(self, modelo, valor_diaria, disponivel, cilindradas):
    super().__init__(modelo, valor_diaria, disponivel)
    self.cilindradas = cilindradas
    if self.cilindradas <= 0:
      raise ValueError("O número de cilindradas deve ser maior que zero.")

    if self not in lista_motos:
      lista_motos.append(self)

  def calcular_valor_locacao_moto(self, dias):
    self.dias = dias

    if self.dias >= 7:
      print(f' (valor_diaria * dias) - 10% desconto = {((self.valor_diaria * dias) - (self.valor_diaria * dias) * 10/100)}')

moto1 = Moto('moto_1', 80, 'False', 150)
print(moto1.calcular_valor_locacao_moto(7))

moto2 = Moto('moto_2', 100, 'True', 200)
print(moto2.calcular_valor_locacao_moto(6))

moto3 = Moto('moto_3', 80, 'False', 150)
print(moto3.calcular_valor_locacao_moto(7))

moto4 = Moto('moto_4', 100, 'True', 200)
print(moto4.calcular_valor_locacao_moto(6))

print("\n--- Lista de motos ---")
for moto in lista_motos:
  print(f'modelo: {moto.modelo}, cilindradas: {moto.cilindradas}, Valor Diária: {moto.valor_diaria}, Disponível: {moto.disponivel}')

for moto in lista_motos:
  if moto.disponivel == 'True':
    lista_veiculos_disponiveis.append(moto)

print("\n--- Veículos disponíveis ---")
for item in lista_veiculos_disponiveis:
    print(f"Modelo: {item.modelo}, Valor Diária: {item.valor_diaria}, Disponível: {item.disponivel}")

lista_clientes = []
class Cliente:
  def __init__(self, nome):
    self.nome = nome
    
    if self not in lista_clientes:
      lista_clientes.append(self)


cliente1 = Cliente('cliente_1')
print(cliente1.nome)

cliente2 = Cliente('cliente_2')
print(cliente2.nome)

cliente3 = Cliente('cliente_3')
print(cliente3.nome)

cliente4 = Cliente('cliente_4')
print(cliente4.nome)

cliente5 = Cliente('cliente_5')
print(cliente5.nome)

cliente6 = Cliente('cliente_6')
print(cliente6.nome)

print('\n lista de veículos disponiveis')
for item in lista_veiculos_disponiveis:
  print(item.modelo)

print('\n lista de clientes')
for item in lista_clientes:
  print(item.nome)

lista_locacao = []
class Locacao:
  def __init__(self, Cliente, Veiculo, dias):
    self.Cliente = Cliente
    self.Veiculo = Veiculo
    self.dias = dias

    if self not in lista_locacao:
      lista_locacao.append(self)

    if self.Cliente not in lista_clientes:
      raise ValueError('cliente não existe')

    if self.Veiculo not in lista_veiculos_disponiveis:
      raise ValueError('veiculo indisponivel')


    if self.Veiculo.disponivel == 'True':
        self.Veiculo.disponivel = 'False'
        lista_veiculos_disponiveis.remove(self.Veiculo)

  def valor_total(self):
    if isinstance(self.Veiculo, Carro):
      return self.Veiculo.calcular_valor_locacao_carro(self.dias)

    elif isinstance(self.Veiculo, Moto):
      return self.Veiculo.calcular_valor_locacao_moto(self.dias)

    else:
      return self.Veiculo.calcular_valor_locacao(self.dias)

  def resumo(self):
    return f'<{self.Cliente.nome}> - <{self.Veiculo.modelo}> - R$ <{self.Veiculo.valor_diaria:.2f}>'

  def finalizar(self):
    if self.Veiculo.disponivel == 'False':
      self.Veiculo.disponivel = 'True'
      lista_veiculos_disponiveis.append(self.Veiculo)
      print(f'{self.Cliente.nome} - {self.Veiculo.modelo} - locacao finalizada')


print('lista veiculos disponiveis (1°)')
for item in lista_veiculos_disponiveis:
  print(f'{item.modelo}, disponivel')

print('\n------------------locações----------------------')

locacao1 = Locacao(cliente1, moto4, 7)
print(f'\n{locacao1.Cliente.nome} - {locacao1.Veiculo.modelo} - {locacao1.dias} dias')
print(locacao1.valor_total())
print(locacao1.resumo())

locacao2 = Locacao(cliente2, veiculo4, 5)
print(f'\n{locacao2.Cliente.nome} - {locacao2.Veiculo.modelo} - {locacao2.dias} dias')
print(locacao2.valor_total())
print(locacao2.resumo())

locacao3 = Locacao(cliente3, carro2, 6)
print(f'\n{locacao3.Cliente.nome} - {locacao3.Veiculo.modelo} - {locacao3.dias} dias')
print(locacao3.valor_total())
print(locacao3.resumo())

locacao4 = Locacao(cliente4, moto2, 7)
print(f'\n{locacao4.Cliente.nome} - {locacao4.Veiculo.modelo} - {locacao4.dias} dias')
print(locacao4.valor_total())
print(locacao4.resumo())

print('\n----------------------------------------')
print('\n lista locacao')
for item in lista_locacao:
  print(item.resumo())

print('\n----------------------------------------')

print('\nlista veiculos disponiveis (2°)')
for item in lista_veiculos_disponiveis:
  print(f'{item.modelo}, R$ {item.valor_diaria},  disponivel')

print('\n----------------------------------------')

locacao3.finalizar()
locacao4.finalizar()
print('\nlista veiculos disponiveis (3°)')
for item in lista_veiculos_disponiveis:
  print(f'{item.modelo}, R$ {item.valor_diaria},  disponivel')

lista_locadora = []
class Locadora:
  def __init__(self, Veiculo, Locacao):
    self.Veiculo = Veiculo
    self.Locacao = Locacao

    if self.Veiculo.modelo not in lista_veiculos_disponiveis:
      raise ValueError('veiculo indisponivel')

    def adicionar_veiculo(self, Veiculo):
      print(f'veiculo {self.Veiculo.modelo} adicionado a veiculos disponiveis')
      lista_veiculo.append(self.Veiculo)

    def veiculos_disponiveis(self):
      print(f'veiculos disponiveis')
      for item in lista_veiculos_disponiveis:
        print(f'{item.modelo} disponivel')

    def realizar_locacao(self, Cliente, Veiculo, dias):
       locacao = Locacao(Cliente, Veiculo, dias)
       print('lista locacao\n')
       for item in lista_locacao:
        print(f' Resumo: {item.resumo()}')

print('\nlista locacao')
for item in lista_locacao:
  print(f' Resumo: {item.resumo()}')

print('\nlista veículos')
for item in lista_veiculo:
  print(f'{item.modelo}')

print('\nlista veiculos disponiveis')
for item in lista_veiculos_disponiveis:
  print(f'{item.modelo}')


print('\n-------------------------------')
locadora1 = Locadora('carro_4', 'locacao_1')
print(locadora1.Veiculo())
locadora1.adicionar_veiculo('carro_6')
