# 2) Figuras geometricas (área)

# Importamos ABC y abstractmethod para crear clases abstractas
from abc import ABC, abstractmethod
# Importamos math para usar constantes matemáticas como pi
import math

# Definimos la clase base abstracta Figura
class Figura(ABC):
    # Decorador que indica que el siguiente método es abstracto
    @abstractmethod
    # Método abstracto que obliga a las subclases a calcular el área
    def area(self) -> float:
        pass  # No tiene implementación en la clase base

    # Decorador que indica que el siguiente método es abstracto
    @abstractmethod
    # Método abstracto que obliga a las subclases a implementar el dibujo
    def dibujar(self):
        pass  # No tiene implementación en la clase base

# Subclase Circulo que hereda de Figura
class Circulo(Figura):
    # Constructor: inicializa el círculo con un radio
    def __init__(self, radio: float):
        self.radio = radio  # Guardamos el radio como atributo de instancia

    # Implementación del cálculo del área para el círculo
    def area(self) -> float:
        return math.pi * self.radio ** 2  # Fórmula del área: π * r²

    # Implementación del método dibujar para el círculo
    def dibujar(self):
        print(f"Dibujando un círculo de radio {self.radio}")  # Muestra info del círculo

# Subclase Rectangulo que hereda de Figura
class Rectangulo(Figura):
    # Constructor: inicializa el rectángulo con ancho y alto
    def __init__(self, ancho: float, alto: float):
        self.ancho = ancho  # Guardamos el ancho como atributo de instancia
        self.alto = alto    # Guardamos el alto como atributo de instancia

    # Implementación del cálculo del área para el rectángulo
    def area(self) -> float:
        return self.ancho * self.alto  # Fórmula del área: ancho * alto

    # Implementación del método dibujar para el rectángulo
    def dibujar(self):
        print(f"Dibujando un rectángulo {self.ancho} x {self.alto}")  # Muestra info del rectángulo

# Subclase Triangulo que hereda de Figura
class Triangulo(Figura):
    # Constructor: inicializa el triángulo con base y altura
    def __init__(self, base: float, altura: float):
        self.base = base      # Guardamos la base como atributo de instancia
        self.altura = altura  # Guardamos la altura como atributo de instancia

    # Implementación del cálculo del área para el triángulo
    def area(self) -> float:
        return (self.base * self.altura) / 2  # Fórmula del área: (base * altura) / 2

    # Implementación del método dibujar para el triángulo
    def dibujar(self):
        print(f"Dibujando un triángulo de base {self.base} y altura {self.altura}")  # Muestra info del triángulo

# Función que recibe cualquier objeto de tipo Figura
def procesar_figura(figura: Figura):
    # Polimorfismo: misma interfaz, distintas implementaciones
    figura.dibujar()  # Llama al método dibujar según el tipo de figura
    print(f"Área = {figura.area():.2f}")  # Imprime el área con 2 decimales

# Punto de entrada principal del programa
if __name__ == "__main__":
    # Creamos una lista con instancias de diferentes figuras
    figuras = [
        Circulo(3),          # Instancia de Circulo con radio 3
        Rectangulo(4, 5),    # Instancia de Rectangulo con ancho 4 y alto 5
        Triangulo(6, 2)      # Instancia de Triangulo con base 6 y altura 2
    ]

    # Iteramos sobre cada figura de la lista
    for f in figuras:
        procesar_figura(f)   # Llamamos a la función para procesar cada figura
        print("-" * 20)      # Imprime una línea separadora entre figuras