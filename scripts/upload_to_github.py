import sys
import os
from github import Github, Auth
from dotenv import load_dotenv

# Принудительно читаем .env
load_dotenv(override=True)

TOKEN = os.getenv("GITHUB_TOKEN", "").strip()
REPO_NAME = os.getenv("GITHUB_REPO", "").strip()

if len(sys.argv) != 3:
    print("Ошибка: нужно 2 аргумента. Пример: python scripts/upload_to_github.py test.json core/test.json")
    sys.exit(1)

local_file = sys.argv[1]
repo_path = sys.argv[2]

print(f"🔄 Проверяем .env: REPO_NAME = '{REPO_NAME}'")

if not TOKEN or not REPO_NAME:
    print("❌ Ошибка: TOKEN или REPO_NAME пустые. Проверь файл .env")
    sys.exit(1)

try:
    auth = Auth.Token(TOKEN)
    gh = Github(auth=auth)
    repo = gh.get_repo(REPO_NAME)
    print(f"✅ Репозиторий '{REPO_NAME}' успешно открыт!")
except Exception as e:
    print(f"❌ Ошибка доступа к репозиторию: {e}")
    sys.exit(1)

with open(local_file, 'r', encoding='utf-8') as f:
    content = f.read()

try:
    existing = repo.get_contents(repo_path)
    repo.update_file(repo_path, "Update via script", content, existing.sha)
    print(f"✅ Обновлен: {repo_path}")
except Exception:
    repo.create_file(repo_path, "Create via script", content)
    print(f"✅ Создан: {repo_path}")
