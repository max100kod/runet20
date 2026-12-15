import sys
import os
from github import Github, Auth
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()
TOKEN = os.getenv("GITHUB_TOKEN")
REPO_NAME = os.getenv("GITHUB_REPO")

if len(sys.argv) != 3:
    print("Использование: python upload_to_github.py <локальный_файл> <путь_в_репо>")
    sys.exit(1)

local_file = sys.argv[1]
repo_path = sys.argv[2]

# ИСПРАВЛЕНИЕ: Используем современный способ авторизации
auth = Auth.Token(TOKEN)
gh = Github(auth=auth)

try:
    repo = gh.get_repo(REPO_NAME)
except Exception as e:
    print(f"❌ Ошибка доступа к репозиторию {REPO_NAME}: {e}")
    sys.exit(1)

# Читаем содержимое локального файла
with open(local_file, 'r', encoding='utf-8') as f:
    content = f.read()

# Пытаемся обновить или создать файл
try:
    existing = repo.get_contents(repo_path)
    repo.update_file(repo_path, f"Update {repo_path} via upload script", content, existing.sha)
    print(f"✅ Обновлен: {repo_path}")
except Exception:
    # Если файла нет, создаем его
    repo.create_file(repo_path, f"Create {repo_path} via upload script", content)
    print(f"✅ Создан: {repo_path}")
