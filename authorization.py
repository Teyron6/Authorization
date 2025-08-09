from main import load_key
from cryptography.fernet import Fernet


def authorization(fernet):
    while True:
        username = input('Введите логин: ')
        passcode  = input('Введите пароль: ')
        with open('passwords.txt', 'r') as file:
            lines = file.readlines()
            accept = False
            for line in lines:
                data = line.rstrip()
                login, password = data.split('|')
                if username==login and passcode==fernet.decrypt(password.encode()).decode():
                    print('Вы авторизованы')
                    accept = True
                    break
        if not accept:
            print('Введен неправильный логин или пароль')
        else:
            break


def main():
    f = Fernet(load_key())
    authorization(f)
    
    
if __name__ == '__main__':
    main()