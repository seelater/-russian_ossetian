import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "65. Ч.2. Ученый"
audio_file = "65. Ч.2. Ученый.mp3"

raw_data = """
Какая у тебя ученая степень? | Цавæр ахуырадон къæпхæн дæм ис? | 
Я кандидат филологических наук | Æз дæн филологон наукæты кандидат | 
Я доктор филологических наук | Æз дæн филологон наукæты доктор | 
Я кандидат технических наук | Æз дæн техникон наукæты кандидат | 
Я доктор технических наук | Æз дæн техникон наукæты доктор | 
Я кандидат исторических наук | Æз дæн историон наукæты кандидат | 
Я доктор исторических наук | Æз дæн историон наукæты доктор | 
Я кандидат философских наук | Æз дæн философон наукæты кандидат | 
Я доктор философских наук | Æз дæн философон наукæты доктор | 
Сколько у вас в институте кандидатов наук? | Уæ институты цал наукæты кандидаты ис? | 
Сколько у вас в институте докторов наук? | Уæ институты цал наукæты докторы ис? | 
Сколько у вас в университете кандидатов наук? | Уæ университеты цал наукæты кандидаты ис? | 
Сколько у вас в университете докторов наук? | Уæ университеты цал наукæты докторы ис? | 
Сколько у вас в техникуме кандидатов наук? | Уæ техникумы цал наукæты кандидаты ис? | 
Сколько у вас в техникуме докторов наук? | Уæ техникумы цал наукæты докторы ис? | 
Он известный ученый | Уый зындгонд ахуыргонд у | 
Кто у вас наиболее видный ученый? | Зындгонддæр ахуыргонд уæм чи у? | 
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

