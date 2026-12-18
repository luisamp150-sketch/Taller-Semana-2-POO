# Universidad Estatal Amazónica (UEA)
# Taller Práctico Semana 2: Mi primer modelo orientado a objetos en Python
# Estudiante: Luis Abel Martínez Pardo
# Docente: Ing. Edwin Gustavo Fernández Sánchez, Mgs.
# Asignatura: 2627 - PROGRAMACIÓN ORIENTADA A OBJETOS (F) -- UEA-L-UFB-030-F

class Vehiculo:
    """Clase que representa un vehículo del mundo real."""

    def __init__(self, marca, modelo, anio, velocidad_actual=0):
        # Atributos de la clase (mínimo 3 requeridos)
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.velocidad_actual = velocidad_actual

    # Método 1: Muestra la información general del vehículo
    def mostrar_informacion(self):
        print(f"Vehículo: {self.marca} {self.modelo} ({self.anio})")
        print(f"Velocidad actual: {self.velocidad_actual} km/h")
        print("-" * 40)

    # Método 2: Aumenta la velocidad del vehículo
    def acelerar(self, incremento):
        if incremento > 0:
            self.velocidad_actual += incremento
            print(
                f"El {self.marca} {self.modelo} aceleró {incremento} km/h. "
                f"Nueva velocidad: {self.velocidad_actual} km/h."
            )
        else:
            print("El incremento de velocidad debe ser mayor a 0.")

    # Método 3: Disminuye la velocidad del vehículo
    def frenar(self, decremento):
        if decremento > 0:
            self.velocidad_actual = max(0, self.velocidad_actual - decremento)
            print(
                f"El {self.marca} {self.modelo} frenó {decremento} km/h. "
                f"Nueva velocidad: {self.velocidad_actual} km/h."
            )
        else:
            print("El decremento de velocidad debe ser mayor a 0.")

# --- Ejecución principal del programa ---
if __name__ == "__main__":
    print("=== REGISTRO Y PRUEBA DE VEHÍCULOS ===\n")

    # Creación de al menos dos objetos diferentes a partir de la clase
    auto_1 = Vehiculo("Toyota", "Corolla", 2022)
    auto_2 = Vehiculo("Chevrolet", "D-Max", 2024, velocidad_actual=40)

    # Uso de los métodos con el primer objeto
    auto_1.mostrar_informacion()
    auto_1.acelerar(50)
    auto_1.frenar(20)
    print()

    # Uso de los métodos con el segundo objeto
    auto_2.mostrar_informacion()
    auto_2.acelerar(35)
    auto_2.frenar(75)
