import requests

url = "https://dolarapi.com/v1/dolares/oficial"

response = requests.get(url)
respuesta_json = response.json()

salir = False

print("bienvenido al banco")
while not salir:
    print("1) comprar dolares\n"
          "2)vender dolares\n"
          "0)salir")
    seleccion = input("ingrese la opcion deseada:")
    if seleccion == "1":
        pesos = int(input("ingrese la cantidad de pesos a vender: "))
        conversion = pesos / respuesta_json["venta"]
        print("tus $", pesos, "valen USD", conversion)
    elif seleccion == "2":
        dolares = int(input("ingrese la cantidad de dolares a vender: "))
        conversion = pesos / respuesta_json["compra"]
        print("tus USD", dolares, "valen $", conversion)
    else:
        salir = True

print("gracias por usar nuestros servicios, vuelva pronto.")