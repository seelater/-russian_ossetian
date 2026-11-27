import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "66. Ч.1. Аптека. Лекарства"
audio_file = "66. Ч.1. Аптека. Лекарства.mp3"

raw_data = """
Где аптека? | Кæм ис аптекæ? | 
Где ближайшая аптека? | Кæм ис хæстæгдæр аптекæ? | 
Дай мне, пожалуйста, средство от кашля | Авæр-ма мын, дæ хорзæхæй, хуыфæджы хос | 
Дай мне, пожалуйста, средство от головной боли | Авæр-ма мын, дæ хорзæхæй, сæрнизы хос | 
Дай мне, пожалуйста, средство от желудочной боли | Авæр-ма мын, дæ хорзæхæй, гуыбыннизы хос | 
Мне нужен йод | Мæн хъæуы йод | 
Мне нужен пенициллин | Мæн хъæуы пенициллин | 
Мне нужны сердечные капли | Мæн хъæуы зæрдæнизы каплитæ | 
Мне нужна вата | Мæн хъæуы бæмбæг | 
Мне нужен термометр | Мæн хъæуы тæвдбарæн | 
Как принимать это лекарство? | Куыд нуазгæ у ацы хос? | 
Принимайте по одному порошку перед едой | Нуазын æй хъæуы иугай порошокгай хæрды размæ | 
Принимайте по одному порошку после еды | Нуазын æй хъæуы иугай порошокгай хæрды фæстæ | 
Принимайте по десять капель перед едой | Нуазын æй хъæуы дæсгай æртахгай хæрды размæ | 
Принимайте по десять капель после еды | Нуазын æй хъæуы дæсгай æртахгай хæрды фæстæ | 
Принимайте по одной чайной ложке перед едой | Нуазын æй хъæуы иугай цайцымæн уидыггай хæрды размæ | 
Принимайте по одной чайной ложке после еды | Нуазын æй хъæуы иугай цайцымæн уидыггай хæрды фæстæ | 
Принимайте по одной столовой ложке перед едой | Нуазын æй хъæуы иугай басцымæн уидыггай хæрды размæ | 
Принимайте по одной столовой ложке после еды | Нуазын æй хъæуы иугай басцымæн уидыггай хæрды фæстæ | 
Прими заказ по этому рецепту | Ацы рецептмæ гæсгæ-ма мын хос скæн | 
Сколько нужно уплатить? | Цас бафидын хъæуы? | 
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

