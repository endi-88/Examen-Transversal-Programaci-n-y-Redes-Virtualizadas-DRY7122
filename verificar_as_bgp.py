#verificar as de BGP

def verificar_asn(asn):
    # Rangos de ASN privados
    if 64512 <= asn <= 65534:
        return "AS Privado (16 bits)\n"
    elif 4200000000 <= asn <= 4294967294:
        return "AS Privado (32 bits)\n"
    elif 1 <= asn <= 4294967295:
        return "AS Público\n"
    else:
        return "Número de AS no válido\n"


while True:
    print("\n=== Verificador de ASN BGP ===")
    print("Escriba 'S' para salir.")

    entrada = input("Ingrese el número de AS: ")

    if entrada.upper() == "S":
        print("Hasta Luego \n")
        break

    try:
        asn = int(entrada)
        resultado = verificar_asn(asn)
        print(f"Resultado: {resultado}\n")
    except ValueError:
        print("Error: Debe ingresar un número entero o 'S' para salir.\n")
