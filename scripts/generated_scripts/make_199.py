import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "69. Ч.15. Деньги"
audio_file = "69. Ч.15. Деньги.mp3"

raw_data = """
Разменяй мне, пожалуйста, пять тысяч рублей | Фæндзай мин сомы-ма мын балыстæг кæн, дæ хорзæхæй | 
Займи мне двадцать тысяч рублей | Æфстау-ма мын ссæдз мин сомы авæр | 
У меня всего десять тысяч рублей | Æдæппæт мæм дæс мин сомы йеддæмæ нæй | 
У меня всего пятнадцать тысяч рублей | Æдæппæт мæм фынддæс мин сомы йеддæмæ нæй | 
Копейка | Капекк | 
Десять рублей | Дæс сомы (туман) | 
Две копейки | Дыууæ капеччы | 
Три копейки | æртæ капеччы | 
Четыре копейки | цыппар капеччы | 
Пять копеек | Фондз капеччы (суари) | 
Десять копеек | Дæс капеччы (дыууæ суарийы) | 
Двести тысяч рублей | Дыууæсæдæ мин сомы | 
Сто тысяч рублей | Сæдæ мин сомы | 
Двадцать пять тысяч рублей | Дыууын фондз мин сомы | 
Сорок тысяч рублей | Цыппор мин сомы | 
Шестьдесят тысяч рублей | Æхсай мин сомы | 
Рубль | Сом | 
Какая цена? | Йæ аргъ цас у? | 
Где указана цена? | Йæ аргъ кæм фыст ис? | 
Дорого | Зынаргъ у | 
Дешево | Аслам у | 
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

