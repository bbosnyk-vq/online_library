from library import Library, StandardUser, Ebook, AudioBook
from various_inspections import PasswordError, booknotavailable, booknotexist
from info import login_user, register_user
def main():
    library = Library()
    library.load_data()
    current_user = None
    while True:
        if current_user is None:
            print('\n=== SYSTEM BIBLIOTECZNY ===')
            print('1. Zaloguj się\n2. Zarejestruj się\n3. Wyjdź z programu')
            choice = input('Wybierz opcję: ')

            if choice == '1':
                current_user = login_user(library.users)
            elif choice == '2':
                new_user = register_user()
                if new_user:
                    library.users.append(new_user)
                    library.save_data()
                    current_user = new_user
            elif choice == '3':
                print("Zamykanie systemu...")
                break
            else:
                print('Nie mamy takiego polecenia ')
                continue
        else:
            print(f'\n--- Witaj, {current_user.name}! (Rola: {current_user.role}) ---')
            #menu użytkownika
            if current_user.role == 'user':
                print('\n1. Katalog\n2. Moje wypożyczenia\n3. Wypożycz książkę\n4. Zwróć książkę\n5. Wyloguj się')
                u_choice = input('Wybierz: ')
                if u_choice == '1':
                    print('\n--- KATALOG KSIĄŻEK ---')
                    for item in library.catalog: 
                        print(item.display_info())
                elif u_choice == '2':
                    if not current_user.info['taking']:
                        print('\nNie wypożyczyłeś jeszcze żadnej książki.')
                    else:
                        print(f'\nTwoje wypożyczone książki (ID): {", ".join(current_user.info["taking"])}')
                elif u_choice == '3':
                    b_id = input('\nPodaj ID książki, którą chcesz wypożyczyć: ')
                    try:
                        library.rent_book(current_user, b_id)
                    except (booknotexist, booknotavailable) as e:
                        print(e)
                elif u_choice == '4':
                    b_id = input('\nPodaj ID książki, którą chcesz zwrócić: ')
                    library.return_book(current_user, b_id)
                
                elif u_choice == '5':
                    current_user = None
            #menu admina
            elif current_user.role == 'admin':
                print('1. Katalog\n2. Dodaj książkę\n3. Użytkownicy\n4. Usuń książkę\n5. Wyloguj się')
                a_choice = input('Wybierz: ')
                
                if a_choice == '1':
                    library.show_catalog()
                
                elif a_choice == '2':
                    while True:
                        type_book = input('\nJaką książkę chcesz dodać\n 1 - Ebook\n 2 - Audiobook\n')
                        if type_book in ['1', '2']:
                            b_id = input("ID: ")
                            title = input("Tytuł: ")
                            author = input("Autor: ")
                            lang = input("jJzyk: ") 
                            if type_book == '1':
                                try:
                                    size = float(input('Rozmiar (MB): '))
                                except ValueError:
                                    print('Błąd: Rozmiar musi być liczbą!')
                                    continue
                                new_item = Ebook(b_id, title, author, lang, False, size)
                            else:
                                dur = int(input('Czas trwania (min):'))
                                new_item = AudioBook(b_id, title, author, lang, False, dur)
                            library.add_book(new_item)
                            print('\nNowa książka została pomyślnie dodana do biblioteki')
                            break
                        else:
                            print('Nie ma takiego polecenia')
                elif a_choice == '3':
                    print('\n--- Lista Użytkowników ---')
                    if not library.users:
                        print('Lista jest pusta.')
                    else:
                        for u in library.users:
                            if u.role == 'user':
                                status = 'Zablokowany' if u.info['is_blocked'] else 'Aktywny'
                                borrowed_ids = ', '.join(map(str, u.info['taking'])) if u.info['taking'] else 'Brak'
                                print(f'Imię: {u.name} | Nazwisko: {u.lastname} | Email: {u.email} | Status: {status} | Pożyczone ID: {borrowed_ids}')
                            
                elif a_choice == '4':
                    try:
                        id_to_delete = int(input('Podaj ID książki, którą chcesz usunąć:'))
                    except ValueError:
                        print('Błąd: pole musi być liczbą!')
                        continue
                    library.delete_book(id_to_delete)
                elif a_choice == '5': current_user = None
main()