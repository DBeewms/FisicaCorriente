

def calcular_corriente(voltaje, resistencia):
    return voltaje / resistencia

def calcular_resistencia(voltaje, corriente):
    return voltaje / corriente

def calcular_voltaje(corriente, resistencia):
    return corriente * resistencia

def resistencia_equivalente_en_serie(resistencias):
    return sum(resistencias)

def resistencia_equivalente_en_paralelo(resistencias):
    inverso_total = sum(1 / r for r in resistencias)
    return 1 / inverso_total if inverso_total != 0 else float('inf')


def main():
    while(True):
        print("1. Calcular Corriente")
        print("2. Calcular Resistencia")
        print("3. Calcular Voltaje")
        print("4. Resistencia Equivalente en Serie")
        print("5. Resistencia Equivalente en Paralelo")
        print("6. Salir")
        
        input("Selecciona la operación que deseas realizar:")
        
        match input():
            case "1":
                voltaje = float(input("Ingrese el voltaje (V): "))
                resistencia = float(input("Ingrese la resistencia (Ω): "))
                corriente = calcular_corriente(voltaje, resistencia)
                print(f"La corriente es: {corriente} A")
            case "2":
                voltaje = float(input("Ingrese el voltaje (V): "))
                corriente = float(input("Ingrese la corriente (A): "))
                resistencia = calcular_resistencia(voltaje, corriente)
                print(f"La resistencia es: {resistencia} Ω")
            case "3":
                corriente = float(input("Ingrese la corriente (A): "))
                resistencia = float(input("Ingrese la resistencia (Ω): "))
                voltaje = calcular_voltaje(corriente, resistencia)
                print(f"El voltaje es: {voltaje} V")
            case "4":
                resistencias = [float(input(f"Ingrese la resistencia {i+1} (Ω): ")) for i in range(int(input("Ingrese el número de resistencias: ")))]
                resistencia_eq = resistencia_equivalente_en_serie(resistencias)
                print(f"La resistencia equivalente en serie es: {resistencia_eq} Ω")
            case "5":
                resistencias = [float(input(f"Ingrese la resistencia {i+1} (Ω): ")) for i in range(int(input("Ingrese el número de resistencias: ")))]
                resistencia_eq = resistencia_equivalente_en_paralelo(resistencias)
                print(f"La resistencia equivalente en paralelo es: {resistencia_eq} Ω")
            case "6":
                print("Saliendo del programa...")
                break
            case _:
                print("Opción no válida. Por favor, seleccione una opción del 1 al 6.")

if __name__ == "__main__":
    main()