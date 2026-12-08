from utils.input_value_until_success import input_value_until_success

print("Majeur ou mineur ?")
input_age = input_value_until_success(
    "Veuillez entrer votre âge : ", int, "Veuillez entrer un entier"
)


def is_adult(age):
    return age >= 18
