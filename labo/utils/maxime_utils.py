class Validator:
    predicate: callable
    error_message: str

    def __init__(self, predicate, error_message):
        self.predicate = predicate
        self.error_message = error_message

    def validate(self, value) -> bool:
        if self.predicate(value):
            return True
        else:
            print(self.error_message)
            return False


def ask_user_input(
    prompt: str, caster: any = str, validators: list[Validator] = [], max_attempts=5
) -> any:
    for _ in range(max_attempts):
        raw_user_input = input(prompt)
        try:
            user_input = caster(raw_user_input)
        except ValueError:
            print("Invalid format for the prompt")
            continue
        if all(validator.validate(user_input) for validator in validators):
            return user_input
    raise ValueError(f"Stopping prompt after {max_attempts} tries")
