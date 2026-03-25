import requests

url = "https://www.whenisthenextmcufilm.com/api"

response = requests.get(url)
respuesta_json = response.json()

salir = False

#print(respuesta_json)

while not salir:
    print("What movie do you want info about?\n" \
    "1)The next one\n" \
    "2)The one after the next one\n" \
    "0)Leave")
    seleccion = input("Select an option:")
    if seleccion == "1":
        print((respuesta_json["title"]), "comes out in", (respuesta_json["days_until"]), "days!\n"
      "Coming out on the", (respuesta_json["release_date"]), "!\n"
      "The Plot:", (respuesta_json["overview"]))
    elif seleccion == "2":
        print((respuesta_json["following_production"]["title"]), "comes out in", (respuesta_json["following_production"]["days_until"]), "days!\n"
      "Coming out on the", (respuesta_json["following_production"]["release_date"]), "!\n"
      "The Plot:", (respuesta_json["following_production"]["overview"]))
    else:
        salir = True
   

        
        
# print(respuesta_json["title"])
# print(respuesta_json["days_until"])
# print(respuesta_json["release_date"])
# print(respuesta_json["overview"])
