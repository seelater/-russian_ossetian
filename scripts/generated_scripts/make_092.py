import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "57. Ч.2. Инвентарь"
audio_file = "57. Ч.2. Инвентарь.mp3"

raw_data = """
У вас сельскохозяйственный инвентарь готов к весенней работе? | Уæ хъæууонхæдзарадон кусæнгæрзтæ цæттæ сты уалдзыгон куыстытæм? | 
У нас сельскохозяйственный инвентарь готов к весенней работе? | махæн нæ хъæууонхæдзарадон кусæнгæрзтæ цæттæ сты уалдзыгон куыстытæм? | 
У вас сельскохозяйственный инвентарь готов к осенней работе? | Уæ хъæууонхæдзарадон кусæнгæрзтæ цæттæ сты фæззыгон куыстытæм? | 
У нас сельскохозяйственный инвентарь готов к осенней работе? | махæн нæ хъæууонхæдзарадон кусæнгæрзтæ цæттæ сты фæззыгон куыстытæм? | 
Мне нужна борона | Похци мæ хъæуы | 
Где можно найти борону? | Похци кæм ссардæуа? | 
Мне нужны вилы | Сагой мæ хъæуы | 
Где можно найти вилы? | Сагой кæм ссардæуа? | 
Мне нужна корзина | Тæскъ мæ хъæуы | 
Где можно найти корзину? | Тæскъ кæм ссардæуа? | 
Мне нужна коса | Цæвæг мæ хъæуы | 
Где можно найти косу? | Цæвæг кæм ссардæуа? | 
Мне нужна лопата | Бел мæ хъæуы | 
Где можно найти лопату? | Бел кæм ссардæуа? | 
Мне нужен плуг | Гутон мæ хъæуы | 
Где можно найти плуг? | Гутон кæм ссардæуа? | 
Мне нужен серп | Æхсырф мæ хъæуы | 
Где можно найти серп? | Æхсырф кæм ссардæуа? | 
Мне нужна тяпка | Рувæн мæ хъæуы | 
Где можно найти тяпку? | Рувæн кæм ссардæуа? | 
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

