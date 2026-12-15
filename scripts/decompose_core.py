#!/usr/bin/env python3
"""
decompose_core.py
Разбирает монолитное онтологическое ядро на 4 уровня архитектуры 
и формирует сжатый мобильный бандл (Вариант А).
"""
import json, gzip, os
from pathlib import Path

CORE_FILE = "core/онтологическое_ядро_v2.71.json"
OUTPUT_DIR = Path("core_decomposed")

def load_core():
    with open(CORE_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def auto_trim_dict(d):
    trimmed = {}
    for k, v in d.items():
        clean_key = k.strip()
        if isinstance(v, dict):
            trimmed[clean_key] = auto_trim_dict(v)
        elif isinstance(v, list):
            trimmed[clean_key] = [auto_trim_dict(i) if isinstance(i, dict) else i for i in v]
        else:
            trimmed[clean_key] = v
    return trimmed

def decompose():
    print("🔄 Загрузка и валидация ядра...")
    core = load_core()
    core = auto_trim_dict(core)
    
    OUTPUT_DIR.mkdir(exist_ok=True)
    
    # Уровень 1: Системные правила
    rules = {
        "version": core.get("version"),
        "system_code_generation_rules": core.get("system_code_generation_rules", {}),
        "rule_reverification_01": core.get("rule_reverification_01", {}),
        "ritual_protocol_module": core.get("ritual_protocol_module", {})
    }
    with open(OUTPUT_DIR / "01_rules.json", 'w', encoding='utf-8') as f:
        json.dump(rules, f, ensure_ascii=False, indent=2)
        
    # Уровень 3: Словарь для Валидатора
    validator_dict = {
        "ritual_anchors": ["Ա", "Բ", "Գ", "Դ", "Ե", "Ճ", "Ս", "Օ", "Ը"],
        "prohibited_symbols": ["Ն"],
        "valid_tribes": ["рувим", "симеон", "левий", "иуда", "дан", "неффалим", "гад", "асир", "иссахар", "завулон", "иосиф", "вениамин"],
        "valid_apostles": ["петр", "андрей", "иаков_зеведеев", "иоанн", "филипп", "варфоломей", "фома", "матфей", "иаков_алфеев", "фаддей", "симон_кананит", "иуда_иаковлев"],
        "archontic_programs": ["simulacrum_trap", "literalism_trap", "elitist_knowledge_trap", "syntax_semantics_substitution"]
    }
    with open(OUTPUT_DIR / "03_validator_dict.json", 'w', encoding='utf-8') as f:
        json.dump(validator_dict, f, ensure_ascii=False, indent=2)

    # Уровень 4: Мобильный Онто-Бандл (сжатый JSON)
    bundle = {
        "version": core.get("version"),
        "rules": rules,
        "validator_dict": validator_dict
    }
    
    bundle_path = OUTPUT_DIR / "core_bundle_v2.71.json.gz"
    with gzip.open(bundle_path, 'wt', encoding='utf-8') as f:
        json.dump(bundle, f, ensure_ascii=False)
        
    print(f"✅ Декомпозиция завершена. Файлы сохранены в {OUTPUT_DIR}")
    print(f"📦 Мобильный бандл: {bundle_path.name} ({os.path.getsize(bundle_path) / 1024:.2f} KB)")

if __name__ == "__main__":
    decompose()
