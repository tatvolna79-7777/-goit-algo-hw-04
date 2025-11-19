'''
Маємо текстовий файл salary.txt, який містить інформацію про щомісячну заробітну плату 
розробників у компанії. Кожен рядок у файлі містить прізвище розробника та 
його заробітну плату, які розділені комою без пробілів.

Завдання: розробити функцію total_salary(path), яка аналізує даний файл і 
повертає загальну та середню суму заробітної плати всіх розробників.

Модуль main1.py відповідає за аналіз файлу із заробітною платою. 
Містить функцію total_salary(path), яка обчислює загальну та середню заробітну плату.
Під час роботи ведемо логування у файлі salary_log.txt через модуль log.py.
Логування у salary_log.txt допомагає відстежувати роботу програми, швидко знаходити 
помилки та контролювати обробку даних, забезпечуючи прозорість і професійний підхід до розробки.
'''

import os
from typing import Tuple, Union
from log import log_info, log_warning, log_error, log_debug

Number = Union[int, float]


def _maybe_int(value: float) -> Number:
    """
    Функція _maybe_int є необов’язковою для роботи програми.
    Ця функція робить результат більш охайним і зручним.
    Якщо число є цілим за значенням — повертає int, інакше float.
    """
    return int(value) if float(value).is_integer() else float(value)


def total_salary(path: str) -> Tuple[Number, Number]:
    """
    Аналізує текстовий файл salary.txt, який містить інформацію
    щодо заробітної плати розробників компанії.

    Параметри:
        path: шлях до файлу з даними

    Повертає кортеж:
        (total_salary, average_salary)

    У випадку помилок:
        - FileNotFoundError — якщо файл не існує або пошкоджено
        - ValueError — якщо рядок некоректний
    """

    log_info(f"Початок обробки файлу: {path}")

    if not isinstance(path, str):
        log_error("Аргумент path має бути рядком.")
        raise TypeError("Аргумент path має бути рядком (str).")

    if not os.path.exists(path):
        log_error(f"Файл не знайдено: {path}")
        raise FileNotFoundError(f"Файл не знайдено: {path}")

    total = 0.0
    count = 0

    try:
        with open(path, "r", encoding="utf-8") as file:
            for lineno, raw_line in enumerate(file, start=1):
                line = raw_line.strip()

                if not line:
                    log_debug(f"Пропущено порожній рядок №{lineno}.")
                    continue

                if "," not in line:
                    log_warning(f"Відсутня кома у рядку №{lineno}: {line}")
                    raise ValueError(f"Некоректний формат у рядку {lineno}: {line!r}")

                name_part, salary_part = line.rsplit(",", 1)
                name = name_part.strip()
                salary_str = salary_part.strip()

                if not name:
                    log_warning(f"Порожнє ім'я у рядку №{lineno}.")
                    raise ValueError(f"Порожнє ім'я у рядку {lineno}: {line!r}")

                if not salary_str:
                    log_warning(f"Порожнє поле зарплати у рядку №{lineno}.")
                    raise ValueError(f"Порожня зарплата у рядку {lineno}: {line!r}")

                try:
                    salary = float(salary_str)
                except ValueError as exc:
                    log_warning(
                        f"Неможливо конвертувати зарплату в число у рядку №{lineno}: {salary_str}"
                    )
                    raise ValueError(
                        f"Некоректне значення зарплати у рядку {lineno}: {salary_str!r}"
                    ) from exc

                total += salary
                count += 1

                log_debug(f"Опрацьовано рядок №{lineno}: {name} — {salary}")

    except FileNotFoundError:
        raise
    except OSError as e:
        log_error(f"Файл пошкоджено або виникла помилка доступу до файлу: {e}")
        raise

    if count == 0:
        log_warning("Файл порожній або не містить валідних записів.")
        return (0, 0)

    average = total / count

    log_info(
        f"Обробку завершено. Загальна сума: {total}, середня зарплата: {average}"
    )

    return _maybe_int(total), _maybe_int(average)


total_sum, average_salary = total_salary("salary.txt")
print(f"Загальна сума заробітної плати: {total_sum}, Середня заробітна плата: {average_salary:.2f}")
