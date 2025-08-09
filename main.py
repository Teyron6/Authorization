import os
from cryptography.fernet import Fernet


def write_key():
    key = Fernet.generate_key()
    with open('key.key', 'wb') as file:
        file.write(key)


def load_key():
    with open('key.key', 'rb') as file:
        key = file.read()
    return key


def add_user(fernet):
    login = input('Введите логин: ')
    password = input('Введите пароль: ')
    with open('passwords.txt', 'a') as file:
        file.write(f'{login}|{fernet.encrypt(password.encode()).decode()}\n')


def view_user_info(fernet):
    with open('passwords.txt', 'r') as file:
        lines = file.readlines()
        for index, line in enumerate(lines):
            data = line.rstrip()
            login, password = data.split('|')
            if index == 0:
                print(f'\nЛогин: {login} | Пароль: {fernet.decrypt(password.encode()).decode()}')
            else:
                print(f'Логин: {login} | Пароль: {fernet.decrypt(password.encode()).decode()}')
           

def main():
    f = Fernet(load_key())
    while True:
        choice = input('\nЧто вы хотите сделать?\n1.Записать пользователя\n2.Посмотреть логины и пароли\nВведите 1 или 2\n')
        if choice == '1':
            add_user(f)
        elif choice == '2':
            view_user_info(f)
        else:
            print('Введите 1(записать пользователя) или 2(посмотреть логины и пароли)')
    

if __name__ == "__main__":
    main()