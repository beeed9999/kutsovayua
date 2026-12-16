import json
from pathlib import Path

# Контакты хранятся рядом с программой: имя — ключ, телефон — значение.
file = Path(__file__).with_name('contacts.json')
contacts = json.loads(file.read_text(encoding='utf-8')) if file.exists() else {}

while True:
    print('\n1 — Добавить   2 — Найти   3 — Изменить')
    print('4 — Удалить    5 — Показать все   0 — Выйти')
    choice = input('Команда: ').strip()

    if choice == '0':
        break

    if choice in ('2', '5'):
        query = input('Часть имени или номера: ').strip() if choice == '2' else ''
        found = False
        for name, phone in contacts.items():
            if query.lower() in name.lower() or query in phone:
                print(name, '—', phone)
                found = True
        if not found:
            print('Записей нет.')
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

    if choice == '4':
        if input(f'Удалить {name}? (да/нет): ').strip().lower() != 'да':
            continue
        del contacts[name]
    else:
        new_name = name
        if choice == '3':
            new_name = input(f'Новое имя (Enter — оставить {name}): ').strip() or name
            if new_name != name and new_name in contacts:
                print('Такое имя уже есть.')
                continue
            phone = input(f'Новый телефон (Enter — оставить {contacts[name]}): ').strip()
            phone = phone or contacts[name]
            del contacts[name]
        else:
            phone = input('Телефон: ').strip()
            if not phone:
                print('Введите телефон.')
                continue
        contacts[new_name] = phone

    file.write_text(json.dumps(contacts, ensure_ascii=False, indent=2), encoding='utf-8')
    print('Сохранено.')
