import json
import os
from datetime import date, timedelta

FILE = "habits.json"


def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)


def save(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


def add():
    print("\nДОБАВЛЕНИЕ ПРИВЫЧКИ")
    name = input("Название: ")
    desc = input("Описание: ")
    target = int(input("Цель в день: "))

    if target <= 0:
        print("Ошибка: цель должна быть больше 0!")
        return
    if target > 10:
        print("Предупреждение: цель > 10, это сложно!")

    habits = load()
    new_id = 1
    if habits:
        new_id = max(h["id"] for h in habits) + 1

    habits.append({
        "id": new_id,
        "name": name,
        "description": desc,
        "target": target,
        "done": 0,
        "history": []
    })
    save(habits)
    print(f"✓ Привычка '{name}' добавлена! ID: {new_id}")

    more = input("Добавить ещё одну привычку? (да/нет): ")
    if more.lower() == "да":
        add()

def view():
    print("\nСПИСОК")
    habits = load()
    if not habits:
        print("Пусто")
        return
    for h in habits:
        print(f"{h['id']}. {h['name']} - {h['done']}/{h['target']}")


def mark():
    print("\nОТМЕТКА ВЫПОЛНЕНИЯ")
    view()
    try:
        id = int(input("ID выполненной привычки: "))
        habits = load()
        for h in habits:
            if h["id"] == id:
                confirm = input(f"Отметить '{h['name']}' как выполненную? (да/нет): ")
                if confirm.lower() == "да":
                    h["done"] += 1
                    h["history"].append(str(date.today()))
                    save(habits)
                    print(f"✓ Отмечено! Теперь: {h['done']}/{h['target']}")
                    print(f"  Последнее выполнение: {date.today()}")
                else:
                    print("Отменено")
                return
        print("Не найдено")
    except:
        print("Ошибка: введи число")

def stats():
    print("\nСТАТИСТИКА")
    habits = load()
    today = date.today()
    week = [str(today - timedelta(days=i)) for i in range(7)]

    for h in habits:
        done_week = sum(1 for d in h["history"] if d in week)
        need = h["target"] * 7
        percent = (done_week / need * 100) if need > 0 else 0
        print(f"{h['name']}: {percent:.0f}% за неделю")


def menu():
    while True:
        print("\n" + "=" * 30)
        print("1. Добавить привычку")
        print("2. Посмотреть привычки")
        print("3. Отметить выполнение")
        print("4. Статистика")
        print("5. Выйти")
        print("6. Помощь")
        print("=" * 30)

        choice = input("Выбери 1-6: ")

        if choice == "1":
            add()
        elif choice == "2":
            view()
        elif choice == "3":
            mark()
        elif choice == "4":
            stats()
        elif choice == "5":
            break
        else:
            print("Ошибка, введи 1-6")
menu()