import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "57. Ч.8. Ферма (неполная)"
audio_file = "57. Ч.8. Ферма (неполная).mp3"

raw_data = """
Где находится ферма крупного рогатого скота? | Кæм и стурвосы фермæ? | 
Где находится ферма свиней? | Кæм и хуыты фермæ? | 
Где находится ферма птиц? | Кæм и мæргъты фермæ? | 
Сколько на ферме голов скота? | Цас ис фермæйы фос? | 
Сколько на ферме дойных коров? | Цас ис фермæйы дуцгæ хъуццытæ? | 
Сколько на ферме яловых коров? | Цас ис фермæйы хуыскъ хъуццытæ? | 
Сколько на ферме свиней? | Цас ис фермæйы хуытæ? | 
Сколько на ферме овец? | Цас ис фермæйы фыстæ? | 
Сколько на ферме птиц? | Цас ис фермæйы мæргътæ? | 
На нашей ферме триста дойных коров, десять тысяч овец | Мах фермæйы ис æртæсæдæ дуцгæ хъуджы, дæс мин фысы | 
На нашей ферме пятьсот дойных коров, десять тысяч овец | Мах фермæйы ис фондзсæдæ дуцгæ хъуджы, дæс мин фысы | 
На нашей ферме триста дойных коров, пятнадцать тысяч овец | Мах фермæйы ис æртæсæдæ дуцгæ хъуджы, фынддæс мин фысы | 
На нашей ферме пятьсот дойных коров, пятнадцать тысяч овец | Мах фермæйы ис фондзсæдæ дуцгæ хъуджы, фынддæс мин фысы | 
Я хочу посмотреть вашу ферму | Мæн фæнды уæ фермæ фенын | 
Мы хотим посмотреть вашу ферму | мах фæнды уæ фермæ фенын | 
Сколько ты в среднем надаиваешь в сутки от каждой коровы? | Цас æрдуцыс суткæ алы хъугæй дæр рæстæмбис нымадæй? | 
Сколько вы в среднем надаиваете в сутки от каждой коровы? | Цас æрдуцут суткæ алы хъугæй дæр рæстæмбис нымадæй? | 
У нас от каждой коровы в среднем надаивают шестнадцать литров | Махмæ алы хъугæй дæр рæстæмбис нымадæй дуцынц æхсæрдæс литры | 
Где содержатся ваши поросята? | Кæм дарут уæ хъыбылты? | 
Где содержатся ваши телята? | Кæм дарут уæ родты? | 
Где содержатся ваши ягнята? | Кæм дарут уæ уæрыччыты? | 
Где содержатся ваши козлята? | Кæм дарут уæ сæныччыты? | 
Где содержатся ваши цыплята? | Кæм дарут уæ цъиуты? | 
Кто у вас лучшая доярка? | Хуыздæр хъугдуцæг уæм чи у? | 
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

