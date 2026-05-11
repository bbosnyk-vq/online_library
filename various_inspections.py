import string
#błąd ogólny
class Library_error(Exception):
    pass

#waliduje złożoność hasła użytkownika
class PasswordError(Library_error):
    def __init__(self, message) -> None:
        super().__init__(f'Error: {message}')
        
class booknotexist(Library_error):
    'Wywołuje błąd, jeśli taka książka nie istnieje w bibliotece'
    def __init__(self, message) -> None:
        super().__init__(f'Error: {message}')
        
class booknotavailable(Library_error):
    'wywołuje błąd, jeśli taka książka nie jest dostępna'
    def __init__(self, message) -> None:
        super().__init__(f'Error: {message}')
#weryfikacja hasła 
def validate_password(password):
    if len(password) < 9:
        raise PasswordError('Password so short')
    digits_count = 0
    letters_count = 0
    special_count = 0
    symbols = list(password)
    for i in symbols:
        if i.isdigit():
            digits_count += 1
        elif i.isalpha():
            letters_count += 1
        elif i in set(string.punctuation):
            special_count += 1
    if digits_count < 4:
        raise PasswordError('Your password need to have minimum 4 digits')
    elif letters_count < 4:
        raise PasswordError('Your password need to have minimum 4 letters')
    elif special_count == 0:
        raise PasswordError('Your password need to have one special symbol')
    
#sprawdzanie nazwy i innych ciągów tekstowych  
def get_valid_str(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value.isalpha() and len(value) >= 2:
            return value.capitalize()
        print("Błąd: Pole musi zawierać tylko litery (min. 2 znaki). Spróbuj ponownie.")
#sprawdzanie emailu
def get_valid_email(email) -> str:
    while True:
        value = input(email)
        if "@" in value and "." in value: 
            return value
        print("Błąd: Niepoprawny format email.")