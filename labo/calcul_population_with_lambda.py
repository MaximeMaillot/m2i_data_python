def input_value_until_success(input_message, caster, valid_condition, error_message):
    while True:
        valeur = caster(input(input_message))
        if valid_condition(valeur):
            return valeur
        print(error_message)


initial_population = input_value_until_success(
    "Quelle est la population initiale ?    ",
    int,
    lambda x: x > 0,
    "Entrer une population initiale supérieur à 0",
)

growth_rate = input_value_until_success(
    "Quel est le taux d'accroissement ?    ",
    float,
    lambda x: x > 0 and x != 1,
    "Entrer un taux supérieur à 0 et différent de 1.",
)

if growth_rate > 1:
    target_population = input_value_until_success(
        "Quelle est la population ciblée ?      ",
        int,
        lambda x: x > initial_population,
        "Avec un taux d'accroissement positif, il faut que la population ciblée soient supérieur à la population initiale",
    )
else:
    target_population = input_value_until_success(
        "Quelle est la population ciblée ?      ",
        int,
        lambda x: x < initial_population,
        "Avec un taux d'accroissement négatif, il faut que la population ciblée soient inférieur à la population initiale",
    )

new_population = initial_population
year = 0
if growth_rate > 1:
    while new_population < target_population:
        new_population *= growth_rate
        year += 1
else:
    while new_population > target_population:
        new_population *= growth_rate
        year += 1

print(
    f"La population initiale de {initial_population} avec un taux d'accroissement de {growth_rate} à atteint la population ciblée de {target_population} en {year} année(s)"
)
