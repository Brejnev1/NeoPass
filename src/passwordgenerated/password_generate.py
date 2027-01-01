import secrets
import string


def choice_digit() -> str:
	first_number = str(secrets.randbelow(10))

	return first_number

def choice_char() -> str:
	first_char = secrets.choice(string.ascii_letters)

	return first_char

def choice_special_character() -> str:
	special_character = secrets.choice(string.punctuation)

	return special_character

def collect_password(length: int) -> str:
    password_chars = []

    methods = (
        choice_digit,
        choice_char,
        choice_special_character
    )

    for _ in range(length):
        method = secrets.choice(methods)
        char = method()
        password_chars.append(char)

    return "".join(password_chars)
