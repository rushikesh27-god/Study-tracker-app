# Study Tracker App

study_data = []

def add_entry():
    date = input("Enter date (DD-MM-YYYY): ")
    subject = input("Enter subject: ")
    hours = float(input("Enter hours studied: "))
    
    study_data.append({
        "date": date,
        "subject": subject,
        "hours": hours
    })
    print("✅ Entry added successfully!\n")

def view_entries():
    if not study_data:
        print("No data available.\n")
        return
    
    print("\n--- Study Records ---")
    for entry in study_data:
        print(f"{entry['date']} | {entry['subject']} | {entry['hours']} hrs")
    print()

def total_hours():
    total = sum(entry["hours"] for entry in study_data)
    print(f"\n📊 Total Study Hours: {total} hrs\n")

def menu():
    while True:
        print("===== Study Tracker =====")
        print("1. Add Study Entry")
        print("2. View Entries")
        print("3. Total Study Hours")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == '1':
            add_entry()
        elif choice == '2':
            view_entries()
        elif choice == '3':
            total_hours()
        elif choice == '4':
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice. Try again.\n")

menu()
