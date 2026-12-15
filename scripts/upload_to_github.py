import sys
import os
from github import Github
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("GITHUB_TOKEN")
REPO_NAME = os.getenv("GITHUB_REPO")

if len(sys.argv) != 3:
    print("Использование: python upload_to_github.py <локальный_файл> <путь_в_репо>")
    sys.exit(1)

local_file = sys.argv[1]
repo_path = sys.argv[2]

gh = Github(TOKEN)
repo = gh.get_repo(REPO_NAME)

with open(local_file, 'r', encoding='utf-8') as f:
    content = f.read()

try:
    existing = repo.get_contents(repo_path)
    repo.update_file(repo_path, f"Update {repo_path}", content, existing.sha)
    print(f"✅ Обновлен: {repo_path}")
except:
    repo.create_file(repo_path, f"Create {repo_path}", content)
    print(f"✅ Создан: {repo_path}")
