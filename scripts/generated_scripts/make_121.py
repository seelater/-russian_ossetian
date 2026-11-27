import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "64. Ч.1. Театр"
audio_file = "64. Ч.1. Театр.mp3"

raw_data = """
Я приглашаю тебя в осетинский драматический театр | Æз дæ хонын ирон драмон театрмæ | 
Я приглашаю вас в осетинский драматический театр | Æз уæ хонын ирон драмон театрмæ | 
Я приглашаю тебя в русский драматический театр | Æз дæ хонын уырыссаг драмон театрмæ | 
Я приглашаю вас в русский драматический театр | Æз уæ хонын уырыссаг драмон театрмæ | 
Что идет сегодня в осетинском театре? | Абон ирон театры цы цæуы? | 
Что идет сегодня в русском театре? | Абон уырыссаг театры цы цæуы? | 
Что идет сегодня в кукольном театре? | Абон куклаты театры цы цæуы? | 
Что идет сегодня в музыкальном театре? | Абон музыкалон театры цы цæуы? | 
Я бы хотел посмотреть какой-нибудь осетинский спектакль | Мæн фæнды исты ирон спектакль фенын | 
Кто написал эту пьесу? | Чи ныффыста ацы пьесæ? | 
Тебе понравился спектакль? | Дæ зæрдæмæ фæцыди спектакль? | 
Какие пьесы из русской драматургии поставил театр за последнее время? | Уырыссаг драматургийæ цавæр пьесæтæ сæвæрдта театр а фæстаг рæстæджы? | 
Какие пьесы из зарубежной драматургии поставил театр за последнее время? | фæсарæйнаг драматургийæ цавæр пьесæтæ сæвæрдта театр а фæстаг рæстæджы? | 
Кто лучший осетинский драматург? | Чи у ирон хуыздæр драматург? | 
Какие пьесы он написал? | Цавæр пьесæтæ ныффыста? | 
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

