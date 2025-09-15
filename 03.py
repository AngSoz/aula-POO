"""
Abaixo estão duas classes: Goku e DarthVader.
Eles possuem certas características que os diferenciam. Essas características são listadas como atributos.
Crie instâncias dessas classes e imprima todos os seus atributos, primeiro Goku, depois DarthVader.
"""

class Goku:
	def __init__(self, cor, caracteristica, lar):
		self.cor = cor
		self.caracteristica = caracteristica
		self.lar = lar

class DarthVader:
	def __init__(self, cor, caracteristica, lar):
		self.cor = cor
		self.caracteristica = caracteristica
		self.lar = lar
  
personagem1 = Goku("preto", "força", "Terra")
personagem2 = DarthVader("preto", "poder", "Estrela da Morte")
