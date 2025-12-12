# clima_poo.py

class DiaClima:
    def __init__(self, dia, temperatura):
        self.__dia = dia
        self.__temperatura = temperatura  # Encapsulamiento

    def obtener_temperatura(self):
        return self.__temperatura

    def __str__(self):
        return f"{self.__dia}: {self.__temperatura}°C"  # Polimorfismo

class SemanaClima:
    def __init__(self):
        self.dias = []

    def agregar_dia(self, dia, temperatura):
        nuevo_dia = DiaClima(dia, temperatura)
        self.dias.append(nuevo_dia)

    def calcular_promedio(self):
        if not self.dias:
            return 0
        total = sum(dia.obtener_temperatura() for dia in self.dias)
        return total / len(self.dias)

    def mostrar_datos(self):
        for dia in self.dias:
            print(dia)

# Ejecución principal
if __name__ == "__main__":
    semana = SemanaClima()
    print("Ingrese las temperaturas diarias:")

    dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    for dia in dias_semana:
        temp = float(input(f"{dia}: "))
        semana.agregar_dia(dia, temp)

    print("\nTemperaturas registradas:")
    semana.mostrar_datos()

    promedio = semana.calcular_promedio()
    print(f"\nPromedio semanal de temperatura: {promedio:.2f}°C")