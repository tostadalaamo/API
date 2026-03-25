import requests

url = "https://www.whenisthenextmcufilm.com/api"

response = requests.get(url)
respuesta_json = response.json()

salir = False

#print(respuesta_json)

while not salir:
    print("1)Cual es la proxima pelicula a salir de Marvel?\n"
          "2)Cuantos dias faltan para que salga?\n" \
          "3)Que fecha sale la proxima pelicula?\n"
          "4)Descripcion de la pelicula\n"
          "0)salir")
    seleccion = input("ingrese la opcion deseada:")
    if seleccion == "1":
        print(respuesta_json["title"])
    elif seleccion == "2":
        print(respuesta_json["days_until"])
    elif seleccion == "3":
        print(respuesta_json["release_date"])
    elif seleccion == "4":
        print(respuesta_json["overview"])
    else:
        salir = True