"""
Criar a classe `Circulo` deve ter:
1. Um **atributo de classe** chamado `PI` que armazena o valor de Pi (use `3.14159`). Este valor deve ser acessível diretamente pela classe.
2. Um **construtor** (`__init__`) que recebe o `raio` do círculo como parâmetro e o armazena como um atributo de instância (`self.raio`).
3. Um **método de instância** chamado `calcular_area()` que retorna a área do círculo. A fórmula para a área é A = πr²
"""
class  Circulo:
	PI = 3.14159 

	def  __init__(self, raio):
		self.raio = raio

	def  calcular_area(self):
		return Circulo.PI * (self.raio ** 2)

cirsulo1 = Circulo(5)
print(f"{cirsulo1.calcular_area():.2f}")