# Definir los comodines y sus mensajes
comodines = {
    "10": "Este es un comodín especial.",
    "7": "Otro comodín personalizado."
}

def verificar_paridad(valor):
    if valor in comodines:
        return comodines[valor]
    try:
        numero = int(valor)
        if numero % 2 == 0:
            return f"El número {numero} es par."
        else:
            return f"El número {numero} es impar."
    except ValueError:
        return "Entrada no válida. Por favor, ingresa un número o un comodín válido."

# Solicitar entrada al usuario
while True:
    entrada = input("Ingresa un número ): ")
    if entrada.lower() == "salir":
        print("¡Hasta luego!")
        break
    print(verificar_paridad(entrada))
    print("nueva linea")
