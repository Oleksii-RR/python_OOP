from conference import Event, Participant, Conference

menu = """
1. Додати подію
2. Зареєструвати учасника
3. Записати учасника на подію
4. Показати всі події
5. Показати всіх учасників
6. Показати учасників події
7. Вийти
"""


def main():
    conference = Conference()

    while True:
        print(menu)
        choice = input("Яку задачу виконати: ")

        match choice:
            case "1":
                print(f"\n[ДОДАВАННЯ ПОДІЇ]")
                title = input("Назва: ")
                date = input("Дата: ")
                event_id = input("ID події: ")
                conference.add_event(Event(title, date, event_id))
                print("Подію додано.")

            case "2":
                print(f"\n[РЕЄСТРАЦІЯ УЧАСНИКА]")
                name = input("Ім'я: ")
                participant_id = input("ID: ")
                conference.register_participant(Participant(name, participant_id))
                print(f"Учасника зареєстровано.")

            case "3":
                print(f"\n[ЗАПИС НА ПОДІЮ]")
                event_id = input("ID події: ")
                participant_id = input("ID учасника: ")
                conference.register_to_event(event_id, participant_id)

            case "4":
                print(f"\n[СПИСОК ПОДІЙ]")
                conference.show_all_events()

            case "5":
                print(f"\n[СПИСОК УЧАСНИКІВ]")
                conference.show_all_participants()

            case "6":
                print(f"\n[УЧАСНИКИ ПОДІЇ]")
                event_id = input("ID події: ")
                conference.show_event_participants(event_id)

            case "7":
                print("Завершення роботи.")
                break

            case _:
                print("Невірний вибір.")


if __name__ == "__main__":
    main()