def convertir_temperature():
    print("=== CONVERSION DE TEMPÉRATURE ===")
    try:
        celsius = float(input("Entrez la température en Celsius : "))
    except ValueError:
        print("Veuillez entrer un nombre valide.")
        return

    # Formules de conversion
    fahrenheit = (celsius * 9 / 5) + 32
    kelvin = celsius + 273.15

    print("\n--- RÉSULTATS ---")
    print(f"Température en Celsius : {celsius:.2f} °C")
    print(f"Température en Fahrenheit : {fahrenheit:.2f} °F")
    print(f"Température en Kelvin : {kelvin:.2f} K")


if __name__ == "__main__":
    convertir_temperature()