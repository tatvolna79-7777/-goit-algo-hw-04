"""
Модуль log.py забезпечить централізоване логування для програми, яку ми в подальшому будемо 
використовувати у файлі main1.py, де будемо обчислювати загальну та середню заробітну 
плату розробників.
Містить функції log_info, log_warning, log_error і log_debug для запису подій у файл.
"""
import logging
import os
from logging.handlers import RotatingFileHandler

# ------------------------------------------------------------------------------
# Конфігурація логування
# ------------------------------------------------------------------------------

# Шлях до файлу логів (створюється автоматично, якщо немає)
LOG_FILE = os.path.join(os.path.dirname(__file__), "salary_log.txt")

# Головний логер
logger = logging.getLogger("salary_logger")
logger.setLevel(logging.DEBUG)

# ------------------------------------------------------------------------------
# Обробник (handler) з ротацією логів:
# - maxBytes=1_000_000  (1 МБ)
# - backupCount=3       (зберігає 3 старі файли)
# ------------------------------------------------------------------------------

file_handler = RotatingFileHandler(
    LOG_FILE,
    maxBytes=1_000_000,
    backupCount=3,
    encoding="utf-8"
)
file_handler.setLevel(logging.DEBUG)

# ------------------------------------------------------------------------------
# Формат логів
# ------------------------------------------------------------------------------

formatter = logging.Formatter(
    "%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
file_handler.setFormatter(formatter)

# Додаємо обробник до логера
if not logger.handlers:
    logger.addHandler(file_handler)

# ------------------------------------------------------------------------------
# Функції для використання в інших модулях
# ------------------------------------------------------------------------------

def log_info(message: str):
    """Логує інформаційне повідомлення."""
    logger.info(message)

def log_warning(message: str):
    """Логує попередження."""
    logger.warning(message)

def log_error(message: str):
    """Логує помилку."""
    logger.error(message)

def log_debug(message: str):
    """Логує debug-повідомлення."""
    logger.debug(message)
