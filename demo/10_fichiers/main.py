import os

file_path = r"./Demos/10_fichiers/fichier.txt"

# if os.path.exists(file_path):
#     file = open(file_path, "r", encoding="UTF-8")
#     data = file.read()
#     file.close()
#     print(data)
# else:
#     file = open(file_path, "w", encoding="UTF-8")
#     file.write("test")
#     file.close()

with open(file_path, "r") as file:
    data = file.read()
    print(data)

print("hello world")