tasks = ["Read", "Walk"]
if len(tasks) == 0:
    print("No tasks.")
# شماره روی صفحه از یک شروع می‌شود.
for number, task in enumerate(tasks, 1):
    print(f"{number}. {task}")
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
print(tasks)
