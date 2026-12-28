tasks = ["Read", "Walk"]
# در هر ذخیره، فهرست تازه جای متن قبلی را می‌گیرد.
with open("tasks.txt", "w", encoding="utf-8") as file:
    for task in tasks:
        file.write(task + "\n")
print("Saved.")
# پس از بسته شدن فایل آن را این بار برای خواندن باز می‌کنیم.
with open("tasks.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
