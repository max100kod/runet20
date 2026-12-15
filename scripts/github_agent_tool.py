import os
from github import Github
from dotenv import load_dotenv

# Загружаем токен из .env файла
load_dotenv()
TOKEN = os.getenv("GITHUB_TOKEN")
REPO_NAME = os.getenv("GITHUB_REPO") # Например: "max100kod/runet20"

# Инициализируем GitHub
gh = Github(TOKEN)
repo = gh.get_repo(REPO_NAME)

def read_file_from_github(file_path):
    """Агент читает файл из репозитория"""
    try:
        content = repo.get_contents(file_path)
        return content.decoded_content.decode('utf-8')
    except Exception as e:
        return f"Ошибка чтения {file_path}: {e}"

def save_file_to_github(file_path, content, commit_message="Agent update: auto-trim applied"):
    """Агент создает или обновляет файл в репозитории"""
    try:
        # Проверяем, существует ли файл
        try:
            existing_file = repo.get_contents(file_path)
            # Обновляем
            repo.update_file(
                path=file_path,
                message=commit_message,
                content=content,
                sha=existing_file.sha
            )
            return f"✅ Файл {file_path} успешно обновлен."
        except:
            # Создаем новый
            repo.create_file(
                path=file_path,
                message=commit_message,
                content=content
            )
            return f"✅ Файл {file_path} успешно создан."
    except Exception as e:
        return f"❌ Ошибка записи в {file_path}: {e}"

# --- Пример использования (можно удалить) ---
if __name__ == "__main__":
    # Тест: прочитать README
    print(read_file_from_github("README.md")[:100] + "...")
    
    # Тест: создать тестовый файл
    test_json = '{\n  "name": "test",\n  "armenian_anchor": "Ա"\n}'
    print(save_file_to_github("data/test_agent_01.json", test_json, "test: agent connection"))
