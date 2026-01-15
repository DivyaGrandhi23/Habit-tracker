habits={}
habits = {}

def add_habit():
    habit_name = input("Enter habit name: ")
    habits[habit_name] = False
    print("Habit added successfully!\n")

def mark_habit():
    habit_name = input("Enter habit name to mark as completed: ")
    if habit_name in habits:
        habits[habit_name] = True
        print("Habit marked as completed!\n")
    else:
        print("Habit not found!\n")
        
def delete_habit():
    habit_name = input("Enter habit name to delete: ")
    if habit_name in habits:
        del habits[habit_name]
        print("Habit deleted successfully!\n")
    else:
        print("Habit not found!\n")
        
def view_habits():
    if not habits:
        print("No habits added yet.\n")
        return

    print("\nYour Habits:")
    for habit, status in habits.items():
        if status:
            print(f"- {habit}: Completed")
        else:
            print(f"- {habit}: Not Completed")
    print()

def menu():
    while True:
        print("========== HABIT TRACKER ==========")
        print("1. Add Habit")
        print("2. Mark Habit as Completed")
        print("3. View Habits")
        print("4. Delete Habit")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_habit()
        elif choice=="2":
            mark_habit()
        elif choice=="3":
            view_habits()
        elif choice=="4":
            delete_habit()
        elif choice=="5":
            print("Goodbye! Keep building good habits")
            break
        else:
            print("Invalid choice. Please try again.\n")
menu()
