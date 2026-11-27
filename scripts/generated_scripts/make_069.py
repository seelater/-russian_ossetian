import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "53. Ч.2. Гость, гостиница"
audio_file = "53. Ч.2. Гость, гостиница.mp3"

raw_data = """
Есть ли здесь гостиница? | Ам уазæгдон ис? | 
Где здесь гостиница? | Ам уазæгдон кæм ис? | 
Ты не видел гостей из Москвы? | Мæскуыйаг уазджыты нæ федтай? | 
Ты не видел туристов из Москвы? | Мæскуыйаг туристты нæ федтай? | 
Ты не видел делегацию из Москвы? | Мæскуыйаг делегацийы нæ федтай? | 
Ты не видел гостей из Таллинна? | таллиннаг уазджыты нæ федтай? | 
Ты не видел туристов из Таллинна? | таллиннаг туристты нæ федтай? | 
Ты не видел делегацию из Таллинна? | таллиннаг делегацийы нæ федтай? | 
Вы не видели гостей из Москвы? | Мæскуыйаг уазджыты нæ федтат? | 
Вы не видели туристов из Москвы? | Мæскуыйаг туристты нæ федтат? | 
Вы не видели делегацию из Москвы? | Мæскуыйаг делегацийы нæ федтат? | 
Вы не видели гостей из Таллинна? | таллиннаг уазджыты нæ федтат? | 
Вы не видели туристов из Таллинна? | таллиннаг туристты нæ федтат? | 
Вы не видели делегацию из Таллинна? | таллиннаг делегацийы нæ федтат? | 
Где они остановились? | Кæм æрфысым кодтой? | 
Куда они уехали? | Кæдæм ацыдысты? | 
Куда они ушли? | Кæдæм ацыдысты? | 
Мы ждем гостей | Мах æнхъæлмæ кæсæм уазджытæм | 
Нас пригласили в гости | Мах хуынд стæм уазæгуаты | 
Мы идем в гости | Мах цæуæм уазæгуаты | 
Проходите, пожалуйста, гости, садитесь | Мидæмæ рацæут, уæ хорзæхæй, уазджытæ, сбадут |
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

