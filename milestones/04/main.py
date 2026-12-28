# نام برنامه را پیش از منو نشان می‌دهیم
print("Daily Task Manager")
print("Welcome!")  # پیام آغاز برنامه

# نام را یک بار می‌پرسیم تا در هر دور منو تکرار نشود.
name = input("Name: ")
print(f"Hello, {name}!")

# هر عضو این فهرست یک کار فعال است.
tasks = []
# فاصله‌های دو طرف را کنار می‌گذاریم تا ورودی خالی را تشخیص دهیم.
task = input("Task: ").strip()
if task != "":
    tasks.append(task)
    print("Added.")
else:
    print("Empty task.")

# بار دوم همان فهرست را ادامه می‌دهیم.
# فاصله‌های دو طرف را کنار می‌گذاریم تا ورودی خالی را تشخیص دهیم.
task = input("Task: ").strip()
if task != "":
    tasks.append(task)
    print("Added.")
else:
    print("Empty task.")
print(tasks)
print(len(tasks))
