"""
Suponha que você esteja criando um jogo inspirado no folclore brasileiro e queira ter uma classe para **Curupiras**. Curupiras são **guardiões das florestas**, têm **altura média de 1,5 metros**, e seu **poder** de preferência é a **controlar o fogo** e eles atingem a **maturidade** aos **50 anos**.
Crie a classe `Curupira` com os atributos `altura`, `poder` e `maturidade`. Note que `altura` e `maturidade` devem ter valores **numéricos**.
Obs.: Atributo de classe
"""
class Curupira:
    altura = 1.5  
    poder = "controlar o fogo"  
    maturidade = 50  
    
    
    
curupira1 = Curupira()
print(f"Altura: {curupira1.altura} metros")

print(Curupira.poder)