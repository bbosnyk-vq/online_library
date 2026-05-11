from abc import ABC, abstractmethod
import json
from various_inspections import Library_error, PasswordError, validate_password, booknotexist, booknotavailable  
from info import StandardUser, AudioBook, Ebook 
class Library:
    'Klasa reprezentująca system biblioteczny. Zarządza użytkownikami i katalogiem książek'
    def __init__(self) -> None:
        self.catalog = []
        self.users = []
    
    # Wczytywanie i zapisywanie danych użytkowników oraz książek do plików JSON
    def load_data(self) -> None:
        try:
            with open('users.json', 'r', encoding='utf-8') as f:
                for item in json.load(f):
                    u = StandardUser(item['first_name'], item['last_name'], item['email'], item['password'], item['role'])
                    u.info['taking'] = item.get('borrowed_books', [])
                    self.users.append(u)
        except: self.users = []
        try:
            with open('books.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.catalog = []
                for b in data:
                    if 'file_size' in b:
                        obj = Ebook(b['id'], b['title'], b['author'], b['language'], b['isborrowed'], b['file_size'])
                    else:
                        obj = AudioBook(b['id'], b['title'], b['author'], b['language'], b['isborrowed'], b['duration'])
                    self.catalog.append(obj)
        except: self.catalog = [] 
        
    def save_data(self) -> None:
        data = [{
        'first_name': u.name, 'last_name': u.lastname, 
        'email': u.email, 'password': u.password, 
        'role': u.role, 'borrowed_books': u.info['taking']
        } for u in self.users]
        with open('users.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
        b_list = [b.__dict__ for b in self.catalog]
        
        with open('books.json', 'w', encoding='utf-8') as f:
            json.dump(b_list, f, ensure_ascii=False, indent=4)
#pokazuje na tablicy, jakie książki są w bibliotece           
    def show_catalog(self) -> None:
        if not self.catalog:
            print('\nBłąd: Katalog jest pusty.')
            return
        header = f'| {"ID":<4} | {"Typ":<10} | {"Tytuł":<30} | {"Autor":<25} | {"Dodatki":<12} |'
        print('\n' + '=' * len(header))
        print(header)
        print('-' * len(header))
        for item in self.catalog:
            if isinstance(item, Ebook):
                b_type = 'E-BOOK'
                extra = f'{item.file_size} MB'
            elif isinstance(item, AudioBook):
                b_type = 'AUDIO'
                extra = f'{item.duration} min'
            else:
                b_type = 'UNKNOWN'
                extra = '-'
            title = (item.title[:27] + '..') if len(item.title) > 30 else item.title
            author = (item.author[:22] + '..') if len(item.author) > 25 else item.author
            print(f'| {item.id:<4} | {b_type:<10} | {title:<30} | {author:<25} | {extra:<12} |')
        print('=' * len(header) + '\n')
#dodać książkę do biblioteki              
    def add_book(self, book : object) -> None:
        self.catalog.append(book)
        self.save_data() 
#usunąć książkę z biblioteki  
    def delete_book(self, book_id: str) -> bool:
        'Usuwa książkę z katalogu na podstawie jej ID'
        length_before = len(self.catalog)
        self.catalog = [book for book in self.catalog if str(book.id) != str(book_id)]
        if len(self.catalog) < length_before:
            self.save_data() 
            print(f'Książka o ID {book_id} została pomyślnie usunięta.')
            return True
        else:
            print(f'Błąd: Nie znaleziono książki o ID {book_id}.')
            return False
#wypożyczyć z biblioteki książkę wybraną przez użytkownika              
    def rent_book(self, user: StandardUser, book_id: str) -> None:
        found_book = None
        for book in self.catalog:
            if str(book.id) == str(book_id):
                found_book = book
                break
        if not found_book:
            raise booknotexist(f"Książka o ID {book_id} nie istnieje w katalogu.")
        
        if found_book.isborrowed:
            raise booknotavailable("Ta książka jest już wypożyczona przez kogoś innego.")
        found_book.isborrowed = True
        user.info['taking'].append(str(book_id))
        self.save_data()
        print(f"Pomyślnie wypożyczono: '{found_book.title}'!")
#zwrócić książkę z biblioteki, którą użytkownik chce zwrócić  
    def return_book(self, user, book_id: str) -> None:
        if str(book_id) not in user.info['taking']:
            print("Błąd: Nie masz wypożyczonej książki o takim ID.")
            return
        user.info['taking'].remove(str(book_id))
        for book in self.catalog:
            if str(book.id) == str(book_id):
                book.isborrowed = False
                break
        self.save_data()
        print(f"Książka o ID {book_id} została pomyślnie zwrócona.")
