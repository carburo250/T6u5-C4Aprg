 #Promedio de notas

def ingresar_notas():
    """Captura las notas de un estudiante en una lista"""
    notas = []
    print("\nIngrese las 5 notas del estudiante (0-100):")
    
    for i in range(5):
        while True:
            try:
                nota = float(input(f"Ingrese la nota {i+1}: "))
                if 0 <= nota <= 100:
                    notas.append(nota)
                    break
                else:
                    print("Error: La nota debe estar entre 0 y 100")
            except ValueError:
                print("Error: Ingrese un número válido")
    
    return notas

def calcular_promedio(lista_notas):
    """Calcula el promedio de una lista de notas"""
    if len(lista_notas) == 0:
        return 0
    return sum(lista_notas) / len(lista_notas)

def mostrar_estado(promedio):
    """Muestra el estado del estudiante según su promedio"""
    if promedio >= 90:
        return "Excelente nota"
    elif promedio >= 80:
        return "Muy buena nota"
    elif promedio >= 70:
        return "Nota satisfactoria"
    else:
        return "Debe mejorar la nota"

def main():
    """Función principal del programa"""
    print("=== SISTEMA DE CALIFICACIONES DE ESTUDIANTES ===")
    
    # Solicitar el número de estudiantes
    while True:
        try:
            num_estudiantes = int(input("\nIngrese el número de estudiantes: "))
            if num_estudiantes > 0:
                break
            else:
                print("Error: Debe ingresar un número mayor a 0")
        except ValueError:
            print("Error: Ingrese un número entero válido")
    
    # Procesar cada estudiante
    for i in range(num_estudiantes):
        print(f"\n{'='*50}")
        print(f"ESTUDIANTE {i+1}")
        print(f"{'='*50}")
        
        # Capturar notas
        notas_estudiante = ingresar_notas()
        
        # Calcular promedio
        promedio = calcular_promedio(notas_estudiante)
        
        # Determinar estado
        estado = mostrar_estado(promedio)
        
        # Mostrar resultados
        print(f"\n--- RESULTADOS DEL ESTUDIANTE {i+1} ---")
        print(f"Notas: {notas_estudiante}")
        print(f"Promedio: {promedio:.2f}")
        print(f"Estado: {estado}")
    
    print(f"\n{'='*50}")
    print("PROCESO COMPLETADO")
    print(f"{'='*50}")

# Ejecutar el programa
if __name__ == "__main__":
    main()