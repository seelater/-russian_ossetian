import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "66. Ч.5. Здоровье"
audio_file = "66. Ч.5. Здоровье.mp3"

raw_data = """
Я здоров | Æз æнæниз дæн | 
Он здоров | уый æнæниз у | 
Я нездоров | Æз рынчын дæн | 
Он нездоров | уый рынчын у | 
Как твое здоровье? | Куыд у де 'нæниздзинад? | 
Будь осторожней, береги свое здоровье | Дæхимæ кæс, хъахъхъæн де 'нæниздзинад | 
Тебе нельзя курить | Дæуæн дымын нæ бæззы | 
Ему нельзя курить | уымæн дымын нæ бæззы | 
Тебе нельзя пить | Дæуæн арахъхъ нуазын нæ бæззы | 
Ему нельзя пить | уымæн арахъхъ нуазын нæ бæззы | 
По состоянию здоровья ты немедленно должен перестать курить | Де 'нæниздзинадмæ гæсгæ дæ æвæстиатæй ныууадзын хъæуы дымын | 
По состоянию здоровья он немедленно должен перестать курить | йе 'нæниздзинадмæ гæсгæ йæ æвæстиатæй ныууадзын хъæуы дымын | 
По состоянию здоровья ты немедленно должен перестать пить | Де 'нæниздзинадмæ гæсгæ дæ æвæстиатæй ныууадзын хъæуы нуазын | 
По состоянию здоровья он немедленно должен перестать пить | йе 'нæниздзинадмæ гæсгæ йæ æвæстиатæй ныууадзын хъæуы нуазын | 
"""

os.makedirs(OUT_DIR, exist_ok=True)
os.makedirs(TEXT_DIR, exist_ok=True)

phrases = []
for line in raw_data.strip().split('\n'):
    if '|' not in line:
        continue
    parts = [p.strip() for p in line.split('|')]
    rus = parts[0]
    oss_raw = parts[1] if len(parts) > 1 else ""
    
    # Сначала берем комментарий после второго символа |
    comment = parts[2] if len(parts) > 2 else ""
    
    # Если после второго | комментария нет, проверяем скобки в конце осетинской фразы
    if not comment and oss_raw.endswith(')'):
        start = oss_raw.rfind('(')
        if start != -1:
            comment = oss_raw[start+1:-1].strip()
            oss = oss_raw[:start].strip()
        else:
            oss = oss_raw
    else:
        oss = oss_raw
        
    phrases.append({"rus": rus, "oss": oss, "comment": comment})

# 1. TXT
txt_path = os.path.join(TEXT_DIR, f"{section_name}.txt")
with open(txt_path, 'w', encoding='utf-8') as f:
    for p in phrases:
        f.write(f"{p['rus']} | {p['oss']} | {p['comment']}\n")

# 2. CSV
csv_path = os.path.join(OUT_DIR, f"{section_name}.csv")
with open(csv_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(["path", "sentence", "sentence_rus", "comment", "lang", "gender", "accent", "duration", "source"])
    
    for p in phrases:
        writer.writerow([
            audio_file, p['oss'], p['rus'], p['comment'], "ose", "male", "iron", "0.00", f"{section_name}.pdf"
        ])

print(f"Готово! Созданы файлы:\n1. {txt_path}\n2. {csv_path}")
print(f"Всего строк: {len(phrases)}")

