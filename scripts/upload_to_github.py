import sys
import os
import subprocess
import shutil

if len(sys.argv) != 3:
    print("Использование: python upload_to_github.py <локальный_файл> <путь_в_репо>")
    sys.exit(1)

local_file = sys.argv[1]
repo_path = sys.argv[2]

print(f"Загрузка: {local_file} -> {repo_path}")

# Создаем папку, если её нет
os.makedirs(os.path.dirname(repo_path), exist_ok=True)

# Копируем файл
shutil.copy(local_file, repo_path)

try:
    print("Синхронизация с GitHub...")
    subprocess.run(["git", "pull", "origin", "main"], check=True, capture_output=True)
    subprocess.run(["git", "add", repo_path], check=True)
    subprocess.run(["git", "commit", "-m", f"Update {repo_path} via script"], check=True, capture_output=True)
    subprocess.run(["git", "push", "origin", "main"], check=True)
    print(f"Успешно загружен в GitHub: {repo_path}")
except subprocess.CalledProcessError as e:
    print(f"Ошибка git: {e}")
    if hasattr(e, "stderr") and e.stderr:
        print(f"Детали: {e.stderr.decode('utf-8')}")
    sys.exit(1)
