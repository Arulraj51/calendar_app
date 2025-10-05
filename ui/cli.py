from core import events

def run_cli():
    while True:
        print("\n1. Add Event\n2. View Events\n3. Exit")
        choice = input("Choice: ")
        if choice == "1":
            title = input("Title: ")
            date = input("Date (YYYY-MM-DD): ")
            time = input("Time (HH:MM): ")
            events.add(title, date, time)
            print("Event added!")
        elif choice == "2":
            for e in events.get_all():
                print(f"{e.id} - {e.title} on {e.date} at {e.time}")
        else:
            break
