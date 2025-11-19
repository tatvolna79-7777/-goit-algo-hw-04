'''
Завдання: розробити скрипт, який приймає шлях до директорії в якості аргументу командного рядка
і візуалізує структуру цієї директорії, виводячи імена всіх піддиректорій та файлів. 
Для кращого візуального сприйняття, імена директорій та файлів мають відрізнятися за кольором.

Функціонал:
- отримує шлях до директорії як аргумент командного рядка
- перевіряє існування шляху та чи є він директорією
- рекурсивно обходить її вміст
- відображає структуру з кольоровим виділенням:
      синій — папки
      зелений — файли
- використовує модулі pathlib, sys та colorama
'''

import sys
from pathlib import Path
from colorama import Fore, Style, init


def print_directory_tree(path: Path, prefix: str = "") -> None:
    '''
    Рекурсивно виводить структуру директорії з піддиректоріями та файлами.

    Папки відображаються синім, файли — зеленим, порожні директорії — жовтим. 
    Для візуалізації використовуємо символіку дерева (├─, ┗─).

    :param path: Path — директорія, яку потрібно обійти
    :param prefix: str — відступи для формування дерева
    '''
    items = sorted(path.iterdir(), key=lambda p: (p.is_file(), p.name.lower()))

    if not items:
        print(f"{prefix}{Fore.YELLOW}<порожньо>{Style.RESET_ALL}")
        return

    for index, item in enumerate(items):
        is_last = index == len(items) - 1
        connector = "┗━ " if is_last else "┣━ "

        if item.is_dir():
            print(f"{prefix}{connector}{Fore.BLUE}{item.name}{Style.RESET_ALL}")
            new_prefix = prefix + ("    " if is_last else "┃   ")
            print_directory_tree(item, new_prefix)
        else:
            print(f"{prefix}{connector}{Fore.GREEN}{item.name}{Style.RESET_ALL}")


def main():
    '''
    Головна функція скрипта:
    - ініціалізує colorama
    - перевіряє аргументи командного рядка
    - перевіряє існування шляху і чи це директорія
    - запускає рекурсивний вивід структури директорії
    '''
    init(autoreset=True)  # Ініціалізація colorama

    if len(sys.argv) != 2:
        print("Помилка: вкажіть шлях до директорії!")
        print("Приклад: python main_3.py /path/to/directory")
        sys.exit(1)

    dir_path = Path(sys.argv[1])

    # Перевірка існування
    if not dir_path.exists():
        print(f"Помилка: шлях '{dir_path}' не існує.")
        sys.exit(1)

    # Перевірка, чи це директорія
    if not dir_path.is_dir():
        print(f"Помилка: '{dir_path}' не є директорією.")
        sys.exit(1)

    print(f"{Fore.CYAN}Структура директорії: {dir_path}{Style.RESET_ALL}\n")
    print_directory_tree(dir_path)


if __name__ == "__main__":
    main()
