
"""
  **Crie a classe `Filme` e defina o construtor da classe com parâmetros como `titulo`, `diretor` e `ano_de_lancamento`.**

**Nas variáveis correspondentes definidas abaixo, crie objetos para "Titanic" (James Cameron, 1997), "Star Wars" (George Lucas, 1977) e "Clube da Luta" (David Fincher, 1999).**
"""

class Filme:
    def __init__(self, titulo, diretor, ano):
        self.titulo = titulo
        self.diretor = diretor
        self.ano = ano
        
filme1 = Filme("Titanic", "James Cameron", 1997)
filme2 = Filme("Star Wars", "George Lucas", 1977)