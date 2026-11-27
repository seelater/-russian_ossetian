import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "65. Ч.19. Урок"
audio_file = "65. Ч.19. Урок.mp3"

raw_data = """
Сколько уроков у вас сегодня? | Абон уæм цал урочы ис? | 
Посиди у меня на уроке | Мæ урочы-ма абад | 
Я хотел бы посетить урок осетинского языка | Мæн фæнды бацæуын ирон æвзаджы урокмæ | 
Мы хотели бы посетить урок осетинского языка | мах фæнды бацæуын ирон æвзаджы урокмæ | 
Я хотел бы посетить урок русской литературы | Мæн фæнды бацæуын уырыссаг литературæйы урокмæ | 
Мы хотели бы посетить урок русской литературы | мах фæнды бацæуын уырыссаг литературæйы урокмæ | 
Я хотел бы посетить урок немецкого языка | Мæн фæнды бацæуын немыцаг æвзаджы урокмæ | 
Мы хотели бы посетить урок немецкого языка | мах фæнды бацæуын немыцаг æвзаджы урокмæ | 
Я хотел бы посетить урок труда | Мæн фæнды бацæуын фæллойы урокмæ | 
Мы хотели бы посетить урок труда | мах фæнды бацæуын фæллойы урокмæ | 
Я хотел бы посетить урок химии | Мæн фæнды бацæуын химийы урокмæ | 
Мы хотели бы посетить урок химии | мах фæнды бацæуын химийы урокмæ | 
Я хотел бы посетить урок физики | Мæн фæнды бацæуын физикæйы урокмæ | 
Мы хотели бы посетить урок физики | мах фæнды бацæуын физикæйы урокмæ | 
Я хотел бы посетить урок математики | Мæн фæнды бацæуын математикæйы урокмæ | 
Мы хотели бы посетить урок математики | мах фæнды бацæуын математикæйы урокмæ | 
Ты приготовил уроки? | Дæ уроктæ сахуыр кодтай? | 
Тогда отдохни | Уæд баулæф | 
Тогда занимайся | Уæд ахуыр кæн | 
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

