import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "67. Ч.2. Писатель"
audio_file = "67. Ч.2. Писатель.mp3"

raw_data = """
Кто тебе больше нравится из осетинских писателей? | Ирон фысджытæй дæ зæрдæмæ тынгдæр чи цæуы? | 
Кто тебе больше нравится из современных осетинских писателей? | Ныртæккæйы ирон фысджытæй дæ зæрдæмæ тынгдæр чи цæуы? | 
Кто, по-твоему, наиболее крупный осетинский прозаик? | Дæумæ гæсгæ, чи у æппæты зынгæдæр ирон прозаик? | 
Кто, по-твоему, наиболее крупный осетинский драматург? | Дæумæ гæсгæ, чи у æппæты зынгæдæр ирон драматург? | 
Кто, по-твоему, наиболее крупный осетинский поэт? | Дæумæ гæсгæ, чи у æппæты зынгæдæр ирон поэт? | 
Чье творчество из осетинских писателей ты лучше знаешь? | Ирон фысджытæй кæй сфæлдыстад хуыздæр зоныс? | 
Из осетинских писателей я больше знаком с творчеством Коста Хетагурова | Ирон фысджытæй æз хуыздæр зонгæ дæн Хетæгкаты Къостайы сфæлдыстадимæ | 
Из осетинских писателей я больше знаком с творчеством Дабе Мамсурова | Ирон фысджытæй æз хуыздæр зонгæ дæн Мамсыраты Дæбейы сфæлдыстадимæ | 
Какой роман осетинского писателя мне прочитать? | Ирон фысджытæй кæй роман бакæсон? | 
Где здесь книжный магазин? | Ам чингуыты дукани кæм ис? | 
Какие книги для детей у вас есть на осетинском языке? | Ирон æвзагыл уæм сывæллæттæн цавæр чингуытæ ис? | 
Покажите мне вон ту книгу | Равдис-ма мæм уæртæ уыцы чиныг | 
Мне нужен русско-осетинский словарь | Мæн хъæуы уырыссаг-ирон дзырдуат | 
Мне нужен осетинско-русский словарь | Мæн хъæуы ирон-уырыссаг дзырдуат | 
Мне нужен осетинско-русско-немецкий словарь | Мæн хъæуы ирон-уырыссаг-немыцаг дзырдуат | 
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

