# نام برنامه را پیش از منو نشان می‌دهیم
print("Daily Task Manager")
print("Welcome!")  # پیام آغاز برنامه

# نام را یک بار می‌پرسیم تا در هر دور منو تکرار نشود.
name = input("Name: ")
print(f"Hello, {name}!")

# هر عضو این فهرست یک کار فعال است.
tasks = []
# در اولین اجرا هنوز فایلی نداریم. فقط همین حالت را مدیریت می‌کنیم.
try:
    with open("tasks.txt", "r", encoding="utf-8") as file:
        for line in file:
            task = line.strip()
            if task != "":
                tasks.append(task)
except FileNotFoundError:
    print("New list.")

# بعد از اجرای هر انتخاب دوباره منو را نشان می‌دهیم.
while True:
    print("Save with 4 before exit.")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Complete a task")
    print("4. Save tasks")
    print("5. Exit")
    option = input("Choice: ")
    if option == "1":
        # فاصله‌های دو طرف را کنار می‌گذاریم تا ورودی خالی را تشخیص دهیم.
        task = input("Task: ").strip()
        if task != "":
            tasks.append(task)
            print("Added.")
        else:
            print("Empty task.")
    elif option == "2":
        if len(tasks) == 0:
            print("No tasks.")
        # شماره روی صفحه از یک شروع می‌شود.
        for number, task in enumerate(tasks, 1):
            print(f"{number}. {task}")
    elif option == "3":
        if len(tasks) == 0:
            print("No tasks.")
        # شماره روی صفحه از یک شروع می‌شود.
        for number, task in enumerate(tasks, 1):
            print(f"{number}. {task}")
        if len(tasks) > 0:
            # فقط شماره‌ای را می‌پذیریم که واقعاً در فهرست دیده می‌شود.
            choice = input("Task number: ").strip()
            found = False
            for number, task in enumerate(tasks, 1):
                if choice == str(number):
                    # اندیس یک واحد از شماره کوچک‌تر است. پس از حذف، پیمایش را متوقف می‌کنیم.
                    tasks.pop(number - 1)
                    found = True
                    print("Completed.")
                    break
            if not found:
                print("Invalid number.")
    elif option == "4":
        # در هر ذخیره، فهرست تازه جای متن قبلی را می‌گیرد.
        with open("tasks.txt", "w", encoding="utf-8") as file:
            for task in tasks:
                file.write(task + "\n")
        print("Saved.")
    elif option == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice.")
