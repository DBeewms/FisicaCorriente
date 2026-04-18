
def calcular_corriente_circuito(voltaje, resistencia):
    return voltaje / resistencia

def calcular_resistencia(voltaje, corriente):
    return voltaje / corriente

def calcular_voltaje(corriente, resistencia):
    return corriente * resistencia


def calcular_resistencia_equivalente_serie(resistencias):
    return sum(resistencias)

def calcular_resistencia_equivalente_paralelo(resistencias):
    inverso_total = sum(1 / r for r in resistencias)
    return 1 / inverso_total if inverso_total != 0 else float('inf')


def main():
    print("El circuito es en serie o en paralelo?")
    tipo_circuito = input("Ingrese 'serie' o 'paralelo': ")
    
    if tipo_circuito.lower() == "serie":
        resistencias = [float(input(f"Ingrese la resistencia {i+1} (Ω): ")) for i in range(int(input("Ingrese el número de resistencias: ")))]
        resistencia_eq = calcular_resistencia_equivalente_serie(resistencias)
        print(f"La resistencia equivalente en serie es: {resistencia_eq} Ω")
        
        voltaje = float(input("Ingrese el voltaje total del circuito (V): "))
        corriente = calcular_corriente_circuito(voltaje, resistencia_eq)
        print(f"La corriente en el circuito es: {corriente} A")
        
        voltaje_kirkhoff = [calcular_voltaje(corriente, resistencias[i]) for i in range(len(resistencias))]
        for i, voltaje_division in enumerate(voltaje_kirkhoff):
            print(f"El voltaje en la resistencia {i+1} es: {voltaje_division} V")
        
    elif tipo_circuito.lower() == "paralelo":
        resistencias = [float(input(f"Ingrese la resistencia {i+1} (Ω): ")) for i in range(int(input("Ingrese el número de resistencias: ")))]
        resistencia_eq = calcular_resistencia_equivalente_paralelo(resistencias)
        print(f"La resistencia equivalente en paralelo es: {resistencia_eq} Ω")
        
        voltaje = float(input("Ingrese el voltaje total del circuito (V): "))
        corriente = calcular_corriente_circuito(voltaje, resistencia_eq)
        print(f"La corriente en el circuito es: {corriente} A")
        
        corriente_kirkhoff = [calcular_corriente_circuito(voltaje, resistencias[i]) for i in range(len(resistencias))]
        for i, corriente_division in enumerate(corriente_kirkhoff):
            print(f"La corriente en la resistencia {i+1} es: {corriente_division} A")
        

if __name__ == "__main__":
    main()