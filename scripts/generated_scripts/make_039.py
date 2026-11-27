import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "39. Дом, квартира"
audio_file = "39. Дом, квартира.mp3"

raw_data = """
В каком доме ты живешь? | Ды кæцы хæдзары цæрыс? | 
У вас хорошая квартира? | Хорз фатер уын ис? | 
У вас хороший дом? | Хорз хæдзар уын ис? | 
Сколько комнат в вашей квартире? | Цал уаты ис уæ фатеры? | 
Сколько комнат в вашем доме? | Цал уаты ис уæ хæдзары? | 
Ты доволен своей квартирой? | Ды фатерæй разы дæ? | 
Вы довольны своей квартирой? | уæ фатерæй разы стут? | 
Ты доволен своим домом? | Ды хæдзарæй разы дæ? | 
Вы довольны своим домом? | уæ хæдзарæй разы стут? | 
У вас хорошая квартира | Махæн хорз фатер ис | 
У вас хороший дом | Махæн хорз хæдзар ис | 
На каком этаже у вас квартира? | Кæцы уæладзыджы ис уæ фатер? | 
Мне нужна отдельная комната на двухдневный срок | Мæн хъæуы хицæн уат дыууæ боны æмгъуыдмæ | 
Мне нужна отдельная комната на недельный срок | Мæн хъæуы хицæн уат къуырийы æмгъуыдмæ | 
Мне нужна отдельная комната на месячный срок | Мæн хъæуы хицæн уат иу мæйы æмгъуыдмæ | 
О цене мы договоримся | Аргъыл бафидаудзыстæм | 
Мне нужна комната на юг | Мæн хъæуы уат хуссарырдæм | 
Мне нужна комната на восток | Мæн хъæуы уат скæсæнырдæм | 
Мне нужна комната на запад | Мæн хъæуы уат ныгуылæнырдæм | 
Мне нужна комната на север | Мæн хъæуы уат цæгатырдæм | 
Я снимаю вашу комнату | Æз уын æххуырсын уæ уат |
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

