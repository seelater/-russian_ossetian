import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "61. Ч.1. Булочные изделия"
audio_file = "61. Ч.1. Булочные изделия.mp3"

raw_data = """
Дай мне, пожалуйста, булку | Авæр-ма мын, дæ хорзæхæй, булкæ | 
Дай мне, пожалуйста, батон | Авæр-ма мын, дæ хорзæхæй, батон | 
Дай мне, пожалуйста, печенье | Авæр-ма мын, дæ хорзæхæй, печенитæ | 
Дай мне, пожалуйста, белый хлеб | Авæр-ма мын, дæ хорзæхæй, урс дзул | 
Дай мне, пожалуйста, черный хлеб | Авæр-ма мын, дæ хорзæхæй, сау дзул | 
Сколько тебе надо? | Цас дæ хъæуы? | 
Мне надо килограмм белого хлеба | Мæн хъæуы килограмм урс дзул | 
Мне надо 2 килограмма белого хлеба | Мæн хъæуы дыууæ килограммы урс дзул | 
Мне надо полтора килограмма черного хлеба | Мæн хъæуы килограмм æмæ 'рдæг сау дзул | 
Мне надо буханку черного хлеба | Мæн хъæуы иу буханкæ сау дзул | 
Мне надо пятьсот граммов печенья | Мæн хъæуы фондзсæдæ граммы печенитæ | 
Мне надо пачку печенья | Мæн хъæуы пачкæ печенитæ | 
Мне надо две пачки печенья | Мæн хъæуы дыууæ пачкæйы печенитæ | 
Завернуть их? | Батухон сæ? | 
Завернуть их вместе? | Батухон сæ иумæ? | 
Да, пожалуйста | О, дæ хорзæхæй | 
Нет, спасибо, я их положу в сумку | Нæ хъæуы, бузныг, сумкæйы сæ нывæрдзынæн | 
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

