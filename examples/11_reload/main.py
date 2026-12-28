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
if len(tasks) == 0:
    print("No tasks.")
# شماره روی صفحه از یک شروع می‌شود.
for number, task in enumerate(tasks, 1):
    print(f"{number}. {task}")
