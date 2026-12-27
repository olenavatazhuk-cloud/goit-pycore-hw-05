from functools import wraps
from typing import Callable


def input_error(func: Callable) -> Callable:
    """
    Декоратор для обробки помилок введення користувача:
    ValueError, KeyError та IndexError.
    """

    @wraps(func)
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Contact not found."
        except IndexError:
            return "Enter the argument for the command."

    return inner


def parse_input(user_input: str) -> tuple[str, list[str]]:
    """
    Розбирає введений користувачем рядок на команду та аргументи.
    Повертає команду в нижньому регістрі та список аргументів.
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd = parts[0].lower()
    args = parts[1:]
    return cmd, args


@input_error
def add_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Додає новий контакт до словника."""
    # Якщо передано менше або більше 2 аргументів, розпакування викличе ValueError
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args: list[str], contacts: dict[str, str]) -> str:
    """Змінює номер телефону існуючого контакту."""
    # Викличе ValueError, якщо аргументів не 2
    name, phone = args
    # Перевірка наявності ключа: якщо імені немає, звернення contacts[name] викличе KeyError
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args: list[str], contacts: dict[str, str]) -> str:
    """Виводить номер телефону за ім'ям контакту."""
    # Якщо список args порожній, звернення args[0] викличе IndexError
    name = args[0]
    # Якщо імені немає у словнику, звернення contacts[name] викличе KeyError
    return contacts[name]


@input_error
def show_all(contacts: dict[str, str]) -> str:
    """Повертає рядок з усіма збереженими контактами."""
    if not contacts:
        return "No contacts saved."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main() -> None:
    """Головний цикл обробки команд бота."""
    contacts: dict[str, str] = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()

