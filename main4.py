"""
Завдання: написати консольного бота помічника, який розпізнаватиме команди,
що вводяться з клавіатури, та буде відповідати згідно із введеною командою.

Консольний помічник-бот, який керує контактами.
Підтримує команди: hello, add, change, phone, all, exit, close.
Імена контактів не чутливі до регістру.
Контакти у команді all виводяться в алфавітному порядку.
Відбувається перевірка на надлишкові аргументи для команд add, change і phone.
Реалізовано базову обробку помилок без використання декораторів.
"""

def parse_input(user_input):
    """
    Розбираємо введений рядок на команду та аргументи.
    Повертає:
        command (str) – команда у нижньому регістрі
        args (list) – список аргументів
    """
    parts = user_input.split()
    if not parts:
        return "", []
    command = parts[0].lower()
    args = parts[1:]
    return command, args


def add_contact(args, contacts):
    """
    Додаємо новий контакт.
    Формат: add <username> <phone>
    """
    if len(args) != 2:
        return "Error: use 'add username phone'."

    name, phone = args
    name_lower = name.lower()
    contacts[name_lower] = (name, phone)  # зберігаємо оригінальне ім'я для виводу
    return "Contact added."


def change_contact(args, contacts):
    """
    Змінюємо номер існуючого контакту.
    Формат: change <username> <phone>
    """
    if len(args) != 2:
        return "Error: use 'change username phone'."

    name, phone = args
    name_lower = name.lower()

    if name_lower not in contacts:
        return "Error: contact does not exist."

    original_name = contacts[name_lower][0]
    contacts[name_lower] = (original_name, phone)
    return "Contact updated."


def show_phone(args, contacts):
    """
    Повертаємо номер телефону для зазначеного контакту.
    Формат: phone <username>
    """
    if len(args) != 1:
        return "Error: use 'phone username'."

    name_lower = args[0].lower()
    if name_lower not in contacts:
        return "Error: contact not found."

    return contacts[name_lower][1]


def show_all(contacts):
    """
    Повертаємо всі збережені контакти у відсортованому порядку.
    """
    if not contacts:
        return "No contacts saved."

    # сортуємо за оригінальним ім'ям
    sorted_contacts = sorted(contacts.values(), key=lambda x: x[0].lower())
    return "\n".join(f"{name}: {phone}" for name, phone in sorted_contacts)


def main():
    """
    Основний цикл роботи бота. Обробляє команди користувача.
    Всі input та print виконуються лише тут.
    """
    contacts = {}

    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue  # пропускаємо порожній ввід

        command, args = parse_input(user_input)

        # Завершення програми
        if command in ("close", "exit"):
            print("Good bye!")
            break

        # Команди користувача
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

        # Обробляємо випадки, коли користувач ввів команду, яку бот не знає.”
        else:
            print("Invalid command. Try again.")


if __name__ == "__main__":
    main()
