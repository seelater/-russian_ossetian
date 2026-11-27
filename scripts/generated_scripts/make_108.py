import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "61. Ч.4. Мясо, колбасы"
audio_file = "61. Ч.4. Мясо, колбасы.mp3"

raw_data = """
У вас есть говядина? | Стуры фыд уæм ис? | 
Взвесь мне два килограмма говядины | Дыууæ килограммы-ма мын стуры фыд абар | 
Взвесь мне два килограмма мяса на фыдджын | Дыууæ килограммы-ма мын фыдджинагæн абар | 
Я шашлык больше люблю из баранины | Æз фысы фыдæй конд физонæг фылдæр уарзын | 
Отрежь мне отсюда два килограмма | Мæнæ-ма мын ардыгæй дыууæ килограммы ралыг кæн | 
У вас есть колбаса? | Къалбас уæм ис? | 
Я бы хотел полкилограмма не очень жирной колбасы | Мæн хъæуы, тынг нард чи нæ уа, ахæм къалбасы 'рдæг | 
Дай мне один килограмм колбасы | Къалбасы килограмм-ма мын авæр | 
Дай мне один килограмм сосисок | сосискæты килограмм-ма мын авæр | 
Дай мне один килограмм сарделек | сарделькæты килограмм-ма мын авæр | 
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

