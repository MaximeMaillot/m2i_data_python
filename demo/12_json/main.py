import json

file_path = "./Demos/12_json/person.json"

with open(file_path, "r", encoding="UTF-8") as file:
    personnes : list = json.load(file)

print(personnes)

personnes.append(
    {
        "prenom" : "Toto",
        "age" : 25,
        "email" : "toto@email.fr"
    }
)

print(personnes)

with open(file_path, "a", encoding="UTF-8") as file:
    json.dump(personnes, file, indent=4)