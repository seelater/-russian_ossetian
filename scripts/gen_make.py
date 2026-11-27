import os
import re

TEMPLATE_FILE = "make_test.py"
LIST_FILE = "audio_list.txt"
OUTPUT_DIR = "generated_scripts"

os.makedirs(OUTPUT_DIR, exist_ok=True)

with open(TEMPLATE_FILE, "r", encoding="utf-8") as f:
    template_code = f.read()

with open(LIST_FILE, "r", encoding="utf-8") as f:
    audio_files = [line.strip() for line in f if line.strip()]

for idx, audio_file in enumerate(audio_files, start=1):
    section_name = os.path.splitext(audio_file)[0]
    script_filename = f"make_{idx:03d}.py"
    script_path = os.path.join(OUTPUT_DIR, script_filename)
    
    # Сохраняем уже заполненный raw_data, если файл существует
    existing_raw_data = 'raw_data = """\n"""'
    if os.path.exists(script_path):
        with open(script_path, "r", encoding="utf-8") as old_f:
            old_content = old_f.read()
            match = re.search(r'raw_data\s*=\s*""".*?"""', old_content, flags=re.DOTALL)
            if match:
                existing_raw_data = match.group(0)

    new_code = template_code.replace(
        'section_name = "1. Приветствие"', 
        f'section_name = "{section_name}"'
    ).replace(
        'audio_file = "1. Приветствие.mp3"', 
        f'audio_file = "{audio_file}"'
    ).replace(
        'raw_data = """\n"""',
        existing_raw_data
    )
    
    with open(script_path, "w", encoding="utf-8") as out_f:
        out_f.write(new_code)

print(f"Готово! Обновлено/создано {len(audio_files)} скриптов в папке '{OUTPUT_DIR}'.")

