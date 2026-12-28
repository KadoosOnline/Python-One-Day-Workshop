# نام برنامه را پیش از منو نشان می‌دهیم
print("Daily Task Manager")
print("Welcome!")  # پیام آغاز برنامه

# نام را یک بار می‌پرسیم تا در هر دور منو تکرار نشود.
name = input("Name: ")
print(f"Hello, {name}!")

# در این مرحله فقط یک بار تصمیم می‌گیریم.
print("1. Add a task")
print("5. Exit")
option = input("Choice: ")
if option == "1":
    task = input("Task: ").strip()
    if task != "":
        print(f"Task: {task}")
    else:
        print("Empty task.")
elif option == "5":
    print("Goodbye!")
else:
    print("Invalid choice.")
