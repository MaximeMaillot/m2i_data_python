import csv

file_path = "./Demos/11_csv/personne.csv"

# with open(file_path, "a", newline="", encoding="UTF-8") as file :
#     writer = csv.writer(file, delimiter=";")
#     # writer.writerow(["Tata", 25, "tata@email.fr"])
#     writer.writerows([["Tata", 25, "tata@email.fr"], ["Tata2", 25, "tata2@email.fr"], ["Tata3", 25, "tata3@email.fr"]])

# with open(file_path, "r", encoding="UTF-8") as file :
#     reader = csv.reader(file, delimiter=";")
#     next(reader)
#     for personne in reader:
#         print(personne)
#         print(personne[0])

# Version dictionnaire :

with open(file_path, "r", encoding="UTF-8") as file :
    reader = list(csv.DictReader(file, delimiter=";"))
    for personne in reader:
        print(personne)
        print(personne["prenom"])