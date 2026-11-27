import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "65. Ч.10. Лекция"
audio_file = "65. Ч.10. Лекция.mp3"

raw_data = """
Сколько у вас сегодня лекций? | Цал лекцийы уæм ис абон? | 
У нас сегодня три лекции | Абон махмæ ис æртæ лекцийы | 
У нас сегодня четыре лекции | Абон махмæ ис цыппар лекцийы | 
Почему ты не на лекции? | Лекцийы цæуылнæ дæ? | 
Почему вы не на лекции? | Лекцийы цæуылнæ стут? | 
Кто читает лекции по осетинскому языку? | Чи кæсы лекцитæ ирон æвзагæй? | 
Кто у вас читает лекции по осетинскому языку? | Чи уæм кæсы лекцитæ ирон æвзагæй? | 
Кто читает лекции по русскому языку? | Чи кæсы лекцитæ уырыссаг æвзагæй? | 
Кто у вас читает лекции по русскому языку? | Чи уæм кæсы лекцитæ уырыссаг æвзагæй? | 
Кто читает лекции по немецкому языку? | Чи кæсы лекцитæ немыцаг æвзагæй? | 
Кто у вас читает лекции по немецкому языку? | Чи уæм кæсы лекцитæ немыцаг æвзагæй? | 
Кто читает лекции по английскому языку? | Чи кæсы лекцитæ англисаг æвзагæй? | 
Кто у вас читает лекции по английскому языку? | Чи уæм кæсы лекцитæ англисаг æвзагæй? | 
Кто читает лекции по истории? | Чи кæсы лекцитæ историйæ? | 
Кто у вас читает лекции по истории? | Чи уæм кæсы лекцитæ историйæ? | 
Кто читает лекции по истории Осетии? | Чи кæсы лекцитæ ирон адæмы историйæ? | 
Кто у вас читает лекции по истории Осетии? | Чи уæм кæсы лекцитæ ирон адæмы историйæ? | 
Кто читает лекции по физике? | Чи кæсы лекцитæ физикæйæ? | 
Кто у вас читает лекции по физике? | Чи уæм кæсы лекцитæ физикæйæ? | 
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

