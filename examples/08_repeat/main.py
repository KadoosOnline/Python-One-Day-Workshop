tasks = ["Read", "Walk"]
# ابتدا فقط نام و سپس نام و شماره را می‌خواهیم.
for task in tasks:
    print(task)
if len(tasks) == 0:
    print("No tasks.")
# شماره روی صفحه از یک شروع می‌شود.
for number, task in enumerate(tasks, 1):
    print(f"{number}. {task}")
# با هر دور یک قدم به پایان نزدیک می‌شویم.
left = 2
while left > 0:
    print(left)
    left = left - 1
