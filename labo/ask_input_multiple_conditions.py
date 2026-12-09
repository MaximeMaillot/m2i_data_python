def ask_input(inputHelper, caster, validators):
    while True:
        try:
            user_input = caster(input(inputHelper))
            if all(validator["condition"](user_input) for validator in validators):
                return user_input
        except ValueError:
            continue


ask_input(
    "Entrez 1 ou 2",
    int,
    [
        {"condition": lambda x: x > 0, "errorHelper": "Entrez 1 ou 2 : "},
        {"condition": lambda x: x < 3, "errorHelper": "Entrez 1 ou 2 : "},
    ],
)
