import requests

url = "https://api.genderize.io"

nombre = input("Ingrese su nombre: ")

parameters = {
    "name": nombre,
    "country_id": "AR"
}


response = requests.get(url, params=parameters)
respuesta_json = response.json()
probabilidad = (respuesta_json["probability"] * 100)


print("The name", nombre, "Has a probability of", probabilidad,"%" , "to be a", (respuesta_json["gender"]))