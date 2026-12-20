from abc import ABC, abstractmethod # Permitir definir as classes abstratas e métodos abstratos

# Definição da classe abstrata Prototype, que serve como base para os protótipos concretos. A classe contém um método abstrato clone, que deve ser implementado pelas subclasses para criar uma cópia do objeto.        
class Prototype(ABC):
    @abstractmethod 
    def clone(self): 
        pass


