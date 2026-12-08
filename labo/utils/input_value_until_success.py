def input_value_until_success(
    input_text: str, caster=float, error_string="Entrez une valeur numérique"
):
    while True:
        try:
            value = caster(input(input_text))
            return value
        except ValueError:
            print(error_string)
