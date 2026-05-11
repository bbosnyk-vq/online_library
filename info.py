from abc import ABC, abstractmethod
from various_inspections import validate_password, get_valid_str, get_valid_email, PasswordError
class User:
    'Klasa bazowa, z której będą dziedziczone dane dotyczące administratora i użytkowników'
    def __init__(self, first_name: str, last_name: str, email: str, password: str, role: str):
        self.name = first_name
        self.lastname = last_name
        # Prywatne pola klasy - dostęp do nich możliwy tylko przez właściwości (gettery)
        self.__email = email
        self.__password = password
        self.role = role
    @property
    def email(self):
        return self.__email
    @property
    def password(self):
        return self.__password   
  
# Dziedziczenie po klasie bazowej User - wykorzystanie super() do rozszerzenia funkcjonalności
class StandardUser(User):
    def __init__(self, first_name: str, last_name: str, email: str, password: str, role: str):
        super().__init__(first_name, last_name, email, password, role)
        self.info = {'taking': [], 'is_blocked': False} 
        
class DigitalResourse(ABC):
    'Klasa bazowa, z której będą dziedziczone dane dotyczące e-booków i audiobooków'
    def __init__(self, id: int, title: str, author: str, language: str, isborrowed: str):
        self.id = id
        self.title = title
        self.author = author
        self.language = language
        self.isborrowed =  isborrowed
# Klasa abstrakcyjna - definiuje wspólny interfejs dla różnych typów zasobów cyfrowych.
# Nie można tworzyć jej instancji bezpośrednio.
    @abstractmethod
    def display_info(self):
        pass

class Ebook(DigitalResourse):
    'Potomek klasy DigitalResourse'
    def __init__(self, id: int, title: str, author: str, language: str, isborrowed: str, file_size_mb: float):
        super().__init__(id, title, author, language, isborrowed)
        self.file_size = file_size_mb
        
    # Polimorfizm - ta sama metoda display_info() działa inaczej dla Ebook i AudioBook.
    def display_info(self) -> str:
        status = "Niedostępna" if self.isborrowed else "Dostępna"
        return f"EBOOK     | ID: {self.id:<3} | Tytuł: {self.title:<30} | Autor: {self.author:<22} | {self.file_size} MB | {status}"
    
class AudioBook(DigitalResourse):
    'Potomek klasy DigitalResourse'
    def __init__(self, id: int, title: str, author: str, language: str, isborrowed: str, duration_minutes: float):
        super().__init__(id, title, author, language, isborrowed)
        self.duration = duration_minutes
    # Polimorfizm - ta sama metoda display_info() działa inaczej dla Ebook i AudioBook.    
    def display_info(self) -> str:
        status = "Niedostępna" if self.isborrowed else "Dostępna"
        return f"AUDIOBOOK | ID: {self.id:<3} | Tytuł: {self.title:<30} | Autor: {self.author:<22} | {self.duration} min | {status}"  
#Pomaga zalogować użytkownika, jeśli ma on nowe konto  
def register_user():
    print('\n--- REJESTRACJA ---')
    first_name = get_valid_str('Wpisz imię:')
    last_name = get_valid_str('Wpisz nazwisko:')
    email = get_valid_email('Podaj email:')
    while True:
        password = input('Podaj hasło:')
        try:
            validate_password(password)
            print("Hasło jest poprawne!")
            return StandardUser(first_name, last_name, email, password, "user")
        except PasswordError as e:
            print(f"Błąd hasła: {e}")
#Pomaga użytkownikowi zalogować się na istniejące konto           
def login_user(library_users: list):
    print('\n---LOGOWANIE---')
    email = get_valid_email('Podaj email:')
    password = input('Podaj hasło:')
    for user in library_users:
        if user.email == email and user.password == password:
            print(f"Zalogowano pomyślnie. Witaj, {user.name}!")
            return user 
       
    print("Błąd: Nieprawidłowe email lub hasło.")
    return None