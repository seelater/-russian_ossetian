import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "50. Ч. 1. В городе, селе"
audio_file = "50. Ч. 1. В городе, селе.mp3"

raw_data = """
Я первый раз в вашем городе | Æз фыццаг хатт дæн сымах горæты | 
Я первый раз в вашем селе | Æз фыццаг хатт дæн сымах хъæуы | 
Мы первый раз в вашем городе | мах фыццаг хатт стæм сымах горæты | 
Мы первый раз в вашем селе | мах фыццаг хатт стæм сымах хъæуы | 
Мне очень понравился ваш город | Мæ зæрдæмæ тынг фæцыди уæ горæт | 
Мне очень понравилось ваше село | Мæ зæрдæмæ тынг фæцыди уæ хъæу | 
Нам очень понравился ваш город | мах зæрдæмæ тынг фæцыди уæ горæт | 
Нам очень понравилось ваше село | мах зæрдæмæ тынг фæцыди уæ хъæу | 
Что можно посмотреть в вашем городе? | Цы фенæн ис уæ горæты? | 
Что можно посмотреть в вашем селе? | Цы фенæн ис уæ хъæуы? | 
Где здесь автобусная станция? | Кæм ис ам автобусты станцæ? | 
Где здесь отделение сбербанка РФ? | Кæм ис ам УФ-йы сбербанкы хайад? | 
Где здесь пункт обмена валюты? | Кæм ис ам валютæ ивæн пункт? | 
Где здесь вокзал? | Кæм ис ам вокзал? | 
Где здесь почта? | Кæм ис ам почтæ? | 
Поезжай, пожалуйста, быстрей | Дæ хорзæхæй, тагъддæр цу | 
Останови машину | Бауром машинæ | 
Останови подводу | Бауром уæрдон | 
Терек течет посередине города Владикавказа | Терк кæлы горæт Дзæуджыхъæуы астæуты |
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

