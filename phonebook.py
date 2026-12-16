import json
from pathlib import Path

# Контакты хранятся рядом с программой: имя — ключ, телефон — значение.
file = Path(__file__).with_name('contacts.json')
contacts = json.loads(file.read_text(encoding='utf-8')) if file.exists() else {}

while True:
    print('\n1 — Добавить   2 — Найти   3 — Изменить')
    print('4 — Удалить    5 — Показать все   0 — Выйти')
    choice = input('Команда: ').strip()

