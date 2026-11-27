import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "32. Турист"
audio_file = "32. Турист.mp3"

raw_data = """
Я турист | Æз дæн турист | 
Мы туристы | мах стæм туристтæ | 
Я приехал из Москвы | Æз ссыдтæн Мæскуыйæ | 
Мы приехали из Москвы | мах ссыдыстæм Мæскуыйæ | 
Я приехал из Липецка | Æз ссыдтæн Липецкæй | 
Мы приехали из Липецка | мах ссыдыстæм Липецкæй | 
Я приехал из Польши | Æз ссыдтæн Польшæйæ | 
Мы приехали из Польши | мах ссыдыстæм Польшæйæ | 
Нас несколько человек | Мах стæм иукъорд адæймаджы | 
Нас 4 человека | Мах стæм цыппар адæймаджы | 
Нас 5 человек | Мах стæм фондз адæймаджы | 
Нас 7 человек | Мах стæм авд адæймаджы | 
Мы приехали познакомиться с Осетией | Мах ссыдыстæм, цæмæй базонгæ уæм Ирыстонимæ | 
Мы приехали познакомиться с Кавказскими горами | Мах ссыдыстæм, цæмæй базонгæ уæм Кавказы хæхтимæ | 
Мы приехали познакомиться с жизнью и обычаями горцев | Мах ссыдыстæм, цæмæй базонгæ уæм хæххон адæмы цард æмæ æгъдæуттимæ | 
Мы приехали познакомиться с родиной Коста Хетагурова | Мах ссыдыстæм, цæмæй базонгæ уæм Хетæгкаты Къостайы райгуырæн бæстæимæ | 
Мы здесь пробудем 4 дня | Мах ам фæуыдзыстæм цыппар боны | 
Мы здесь пробудем 6 дней | Мах ам фæуыдзыстæм æхсæз боны | 
Мы здесь пробудем 10 дней | Мах ам фæуыдзыстæм дæс боны |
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

