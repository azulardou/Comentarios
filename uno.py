# 1) Animales y sonido:

# Importamos ABC y abstractmethod para crear clases abstractas
from abc import ABC, abstractmethod

# Definimos la clase base abstracta Animal
class Animal(ABC):
    # Constructor: inicializa el animal con un nombre
    def __init__(self, nombre):
        # Guardamos el nombre como atributo de instancia
        self.nombre = nombre

    # Decorador que indica que el siguiente método es abstracto
    @abstractmethod
    # Método abstracto: obliga a las subclases a implementar este método
    def hacer_sonido(self):
        pass  # No tiene implementación en la clase base

# Subclase Perro que hereda de Animal
class Perro(Animal):
    # Implementación del método hacer_sonido para el Perro
    def hacer_sonido(self):
        return f"{self.nombre} dice: Guau!"  # Retorna el sonido del perro

# Subclase Gato que hereda de Animal
class Gato(Animal):
    # Implementación del método hacer_sonido para el Gato
    def hacer_sonido(self):
        return f"{self.nombre} dice: Miau!"  # Retorna el sonido del gato

# Subclase Pajaro que hereda de Animal
class Pajaro(Animal):
    # Implementación del método hacer_sonido para el Pajaro
    def hacer_sonido(self):
        return f"{self.nombre} dice: Pío pío!"  # Retorna el sonido del pájaro

# Función que recibe cualquier objeto de tipo Animal
def reproducir_sonido(animal: Animal):
    # Polimorfismo: el mismo método se comporta distinto según la subclase
    print(animal.hacer_sonido())  # Imprime el sonido según el tipo de animal

# Punto de entrada principal del programa
if __name__ == "__main__":
    # Creamos una lista con instancias de diferentes animales
    animales = [
        Perro("Firulais"),   # Instancia de Perro con nombre "Firulais"
        Gato("Misu"),        # Instancia de Gato con nombre "Misu"
        Pajaro("Piolín")     # Instancia de Pajaro con nombre "Piolín"
    ]

    # Iteramos sobre cada animal de la lista
    for a in animales:
        reproducir_sonido(a)  # Llamamos a la función para reproducir su sonido