import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "69. Ч.14. Охота"
audio_file = "69. Ч.14. Охота.mp3"

raw_data = """
Я хочу пойти с тобой на охоту | Мæн фæнды демæ цуаны ацæуын | 
Поведи меня, пожалуйста, на медведя | Ахон-ма мæ, дæ хорзæхæй, æрсытæ кæм ис, уырдæм | 
Поведи нас, пожалуйста, на медведя | Ахон-ма нæ, дæ хорзæхæй, æрсытæ кæм ис, уырдæм | 
Поведи меня, пожалуйста, на кабанов | Ахон-ма мæ, дæ хорзæхæй, хъæддаг хуытæ кæм ис, уырдæм | 
Поведи нас, пожалуйста, на кабанов | Ахон-ма нæ, дæ хорзæхæй, хъæддаг хуытæ кæм ис, уырдæм | 
Пойдем на охоту | Цом цуаны | 
Пойдем послезавтра на охоту | Цом иннæбон цуаны | 
Пойдем во вторник на охоту | Цом дыццæджы цуаны | 
Какое у тебя ружье? | Цавæр топп дæм ис? | 
У меня одноствольное ружье | Мæнмæ ис иуæхстон топп | 
У меня двуствольное ружье | Мæнмæ ис дыууæхстон топп | 
Ты хорошо знаешь здешние места? | Ды амы бынæттæ хорз зоныс? | 
Ты хорошо знаешь леса? | Ды хъæдтæ хорз зоныс? | 
Ты хорошо знаешь звериные тропы? | Ды сырдты ауайæнтæ хорз зоныс? | 
Мне нужны пистоны | Мæн хъæуы пистонтæ | 
Дай мне пистоны | ратт-ма мын пистонтæ | 
Мне нужен порох | Мæн хъæуы топпыхос | 
Дай мне порох | ратт-ма мын топпыхос | 
Мне нужен свинец | Мæн хъæуы зды | 
Дай мне свинец | ратт-ма мын зды | 
Мне нужны пули | Мæн хъæуы нæмгуытæ | 
Дай мне пули | ратт-ма мын нæмгуытæ | 
Я сяду в засаде | Æз рындзыл сбаддзынæн | 
Ты пойдешь гонщиком? | Скъæрæгæй цæуыс? | 
У тебя есть охотничья собака? Возьми ее с собой | Цуанон куыдз дæм ис? Демæ-ма йæ ракæ | 
Кого ты убил? | Цы амардтай? | 
Я убил косулю | Æз амардтон сæгуыт | 
Я убил волка | Æз амардтон бирæгъ | 
Я убил лису | Æз амардтон рувас | 
Я убил зайца | Æз амардтон тæрхъус | 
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

