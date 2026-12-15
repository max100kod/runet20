#!/usr/bin/env python3
"""
validate_dataset.py
Проверяет сгенерированный JSONL датасет на онтологическую гигиену перед передачей или обучением.
"""
import json, sys, os

def validate_dataset(filepath):
    if not os.path.exists(filepath):
        print(f"❌ Ошибка: Файл {filepath} не найден.")
        return False

    print(f"🔍 Начинаю валидацию: {filepath}")
    errors = []
    
    with open(filepath, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line: continue
            
            try:
                data = json.loads(line)
            except json.JSONDecodeError as e:
                errors.append(f"Строка {line_num}: Невалидный JSON - {e}")
                continue
            
            for msg in data.get("messages", []):
                content = msg.get("content", "").lower()
                
                # 1. Проверка символической гигиены (наличие Ա в ритуальных контекстах)
                if "якорь" in content or "ритуал" in content:
                    if "Ա" not in msg.get("content", ""):
                        errors.append(f"Строка {line_num}: Упоминается ритуал/якорь, но отсутствует символ Ա (U+0531)")
                
                # 2. Проверка на запрещённые подмены
                if ("символ a" in content or "символ а" in content) and "Ա" not in msg.get("content", ""):
                    errors.append(f"Строка {line_num}: Возможная подмена символа Ա на латинскую/кириллическую А")

    if errors:
        print("❌ Валидация не пройдена. Найдены ошибки:")
        for err in errors[:10]: # Показываем первые 10 ошибок
            print(f"  - {err}")
        return False
    else:
        print("✅ Валидация пройдена успешно!")
        print("🛡️ Онтологическая гигиена соблюдена: символы на месте, структура JSON корректна.")
        return True

if __name__ == "__main__":
    target_file = sys.argv[1] if len(sys.argv) > 1 else "runet2_dataset_scaled_v1.jsonl"
    success = validate_dataset(target_file)
    sys.exit(0 if success else 1)
