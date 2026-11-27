import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "16. Тост"
audio_file = "16. Тост.mp3"

raw_data = """
Я пью за мир | Æз нуазын сабырдзинады тыххæй |
Выпьем за мир | бананзæм сабырдзинады тыххæй |
Я пью за дружбу между народами | Æз нуазын адæмты 'хсæн хæлардзинады тыххæй |
Выпьем за дружбу между народами | бананзæм адæмты 'хсæн хæлардзинады тыххæй |
Я пью за нашу Родину | Æз нуазын нæ Райгуырæн бæстæйы тыххæй |
Выпьем за нашу Родину | бананзæм нæ Райгуырæн бæстæйы тыххæй |
Я пью за счастливую Осетию | Æз нуазын амондджын Ирыстоны тыххæй |
Выпьем за счастливую Осетию | бананзæм амондджын Ирыстоны тыххæй |
Я пью за край красоты и богатства, за Осетию | Æз нуазын райдзаст æмæ бæркадджын Ирыстоны тыххæй |
Выпьем за край красоты и богатства, за Осетию | бананзæм райдзаст æмæ бæркадджын Ирыстоны тыххæй |
Я пью за здоровье хозяев | Æз нуазын фысымты цæрæнбоны тыххæй |
Выпьем за здоровье хозяев | бананзæм фысымты цæрæнбоны тыххæй |
Я пью за ваше здоровье | Æз нуазын уæ цæрæнбоны тыххæй |
Выпьем за ваше здоровье | бананзæм уæ цæрæнбоны тыххæй |
Я пью за твои успехи | Æз нуазын дæу æнтыстдзинæдты тыххæй |
Выпьем за твои успехи | бананзæм дæу æнтыстдзинæдты тыххæй |
Я пью за ваши успехи | Æз нуазын сымах æнтыстдзинæдты тыххæй |
Выпьем за ваши успехи | бананзæм сымах æнтыстдзинæдты тыххæй |
Я пью за нашу дружбу | Æз нуазын нæ хæлардзинады тыххæй |
Выпьем за нашу дружбу | бананзæм нæ хæлардзинады тыххæй |
Я пью за светлое будущее | Æз нуазын рухс фидæны тыххæй |
Выпьем за светлое будущее | бананзæм рухс фидæны тыххæй |
Я пью за Бога | Æз нуазын Хуыцауы тыххæй |
Выпьем за Бога | бананзæм Хуыцауы тыххæй |
Я пью за Уастырджи (св. Георгия) | Æз нуазын Уастырджийы тыххæй |
Выпьем за Уастырджи (св. Георгия) | бананзæм Уастырджийы тыххæй |
Я пью за изобилие | Æз нуазын бæркады тыххæй |
Выпьем за изобилие | бананзæм бæркады тыххæй |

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

