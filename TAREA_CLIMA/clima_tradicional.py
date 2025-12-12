# clima_tradicional.py
# Solución usando programación tradicional (funciones)

def ingresar_temperaturas():
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    temperaturas = []
    print("Ingrese las temperaturas diarias:")
    for dia in dias:
        temp = float(input(f"{dia}: "))
        temperaturas.append(temp)
    return temperaturas

def calcular_promedio(temperaturas):
    return sum(temperaturas) / len(temperaturas)

def mostrar_temperaturas(temperaturas):
    dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    print("\nTemperaturas registradas:")
    for i in range(len(dias)):
        print(f"{dias[i]}: {temperaturas[i]}°C")

# Ejecución principal
if __name__ == "__main__":
    temps = ingresar_temperaturas()
    mostrar_temperaturas(temps)
    promedio = calcular_promedio(temps)
    print(f"\nPromedio semanal de temperatura: {promedio:.2f}°C")
