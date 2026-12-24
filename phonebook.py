import json
import re
from pathlib import Path


def validate_name(name):
    """Проверить имя контакта."""
    if not 2 <= len(name) <= 100:
        return False
    return (any(ch.isalpha() for ch in name)
            and all(ch.isalpha() or ch in ' .-' for ch in name))


def validate_phone(phone):
    """Проверить телефонный номер."""
    digits = re.sub(r"\D", "", phone)
    allowed = r"\+?(?:[0-9]+[ -]?)?(?:\([0-9]+\)[ -]?)?[0-9]+(?:[ -][0-9]+)*"
    return bool(re.fullmatch(allowed, phone)) and 7 <= len(digits) <= 15


def search_contacts(contacts, query):
    """Показать совпадения по части имени или телефона."""
    found = False
    for name, phone in contacts.items():
        if query.lower() in name.lower() or query in phone:
            print(name, '—', phone)
            found = True
    if not found:
        print('Записей нет.')


# Контакты хранятся рядом с программой: имя — ключ, телефон — значение.
file = Path(__file__).with_name('contacts.json')
try:
    contacts = json.loads(file.read_text(encoding='utf-8'))
    if not isinstance(contacts, dict) or not all(
        name.strip() and isinstance(phone, str) and phone.strip()
        for name, phone in contacts.items()
    ):
        raise ValueError
except FileNotFoundError:
    contacts = {}
except ValueError:
    raise SystemExit('Ошибка формата contacts.json. Файл оставлен без изменений.')
except OSError as error:
    raise SystemExit(f'Не удалось прочитать справочник: {error}')

while True:
    print('\n1 — Добавить   2 — Найти   3 — Изменить')
    print('4 — Удалить    5 — Показать все   0 — Выйти')
    choice = input('Команда: ').strip()

    if choice == '0':
        break

    if choice in ('2', '5'):
        query = input('Часть имени или номера: ').strip() if choice == '2' else ''
        if choice == '2' and not query:
            print('Введите имя или часть номера.')
            continue
        search_contacts(contacts, query)
        continue

    if choice not in ('1', '3', '4'):
        print('Введите цифру из меню.')
        continue

    name = input('Имя контакта: ').strip()
    if not name:
        print('Введите имя.')
        continue
    if choice == '1' and name in contacts:
        print('Такое имя уже есть. Для изменения выберите 3.')
        continue

    if choice in ('3', '4') and name not in contacts:
        print('Контакт не найден. Укажите имя как в списке.')
        continue

    updated = contacts.copy()
    if choice == '4':
        if input(f'Удалить {name}? (да/нет): ').strip().lower() != 'да':
            continue
        del updated[name]
    else:
        editing = choice == '3'
        new_name = name
        if editing:
            new_name = input(f'Новое имя (Enter — оставить {name}): ').strip() or name
        if not validate_name(new_name):
            print('Имя: 2–100 символов, хотя бы одна буква. '
                  'Допустимы буквы, пробелы, дефисы и точки.')
            continue
        if new_name != name and new_name in contacts:
            print('Такое имя уже есть.')
            continue

        if editing:
            phone = input(f'Новый телефон (Enter — оставить {contacts[name]}): ').strip()
            phone = phone or contacts[name]
        else:
            phone = input('Телефон: ').strip()
        if not validate_phone(phone):
            print('Нужно 7–15 цифр. Пример: +7 (900) 123-45-67.')
            continue
        if editing:
            del updated[name]
        updated[new_name] = phone

    # Заменяем исходный файл только после успешной записи всех данных.
    temp = file.with_suffix('.json.tmp')
    try:
        text = json.dumps(updated, ensure_ascii=False, indent=2)
        temp.write_text(text, encoding='utf-8')
        temp.replace(file)
    except OSError as error:
        print(f'Не удалось сохранить контакты: {error}')
        continue
    contacts = updated
    print('Сохранено.')
