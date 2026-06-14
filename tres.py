# 3) Vehículos y movimientos:

# Importamos ABC y abstractmethod para crear clases abstractas
from abc import ABC, abstractmethod

# Definimos la clase base abstracta Vehiculo
class Vehiculo(ABC):
    # Constructor: inicializa el vehículo con una marca
    def __init__(self, marca: str):
        self.marca = marca  # Guardamos la marca como atributo de instancia

    # Decorador que indica que el siguiente método es abstracto
    @abstractmethod
    # Método abstracto que obliga a las subclases a implementar arrancar
    def arrancar(self):
        pass  # No tiene implementación en la clase base

    # Decorador que indica que el siguiente método es abstracto
    @abstractmethod
    # Método abstracto que obliga a las subclases a implementar moverse
    def moverse(self):
        pass  # No tiene implementación en la clase base

# Subclase Auto que hereda de Vehiculo
class Auto(Vehiculo):
    # Implementación del método arrancar para el Auto
    def arrancar(self):
        print(f"Auto {self.marca} arrancando con llave.")  # Muestra cómo arranca el auto

    # Implementación del método moverse para el Auto
    def moverse(self):
        print(f"Auto {self.marca} circulando por la carretera.")  # Muestra cómo se mueve el auto

# Subclase Moto que hereda de Vehiculo
class Moto(Vehiculo):
    # Implementación del método arrancar para la Moto
    def arrancar(self):
        print(f"Moto {self.marca} arrancando con botón eléctrico.")  # Muestra cómo arranca la moto

    # Implementación del método moverse para la Moto
    def moverse(self):
        print(f"Moto {self.marca} avanzando entre el tráfico.")  # Muestra cómo se mueve la moto

# Subclase Camion que hereda de Vehiculo
class Camion(Vehiculo):
    # Implementación del método arrancar para el Camion
    def arrancar(self):
        print(f"Camión {self.marca} encendiendo motor diésel.")  # Muestra cómo arranca el camión

    # Implementación del método moverse para el Camion
    def moverse(self):
        print(f"Camión {self.marca} transportando carga pesada.")  # Muestra cómo se mueve el camión

# Función que recibe cualquier objeto de tipo Vehiculo
def iniciar_viaje(vehiculo: Vehiculo):
    # Polimorfismo: misma llamada, diferente comportamiento
    vehiculo.arrancar()  # Llama al método arrancar según el tipo de vehículo
    vehiculo.moverse()   # Llama al método moverse según el tipo de vehículo

# Punto de entrada principal del programa
if __name__ == "__main__":
    # Creamos una lista con instancias de diferentes vehículos
    flota = [
        Auto("Toyota"),    # Instancia de Auto con marca "Toyota"
        Moto("Yamaha"),    # Instancia de Moto con marca "Yamaha"
        Camion("Volvo")    # Instancia de Camion con marca "Volvo"
    ]

    # Iteramos sobre cada vehículo de la flota
    for v in flota:
        iniciar_viaje(v)   # Llamamos a la función para iniciar el viaje de cada vehículo
        print("-" * 20)    # Imprime una línea separadora entre vehículos