import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "23. Профессия"
audio_file = "23. Профессия.mp3"

raw_data = """
Какая у тебя профессия? | Цавæр професси дæм ис? | 
Какая у вас профессия? | Цавæр професси уæм ис? | 
Где ты работаешь? | Кæм кусыс? | 
Кем ты работаешь? | Цы куыст кæныс? | 
Я предприниматель | Æз дæн амалгæнæг | 
Он предприниматель | Уый у амалгæнæг | 
Я артист | Æз дæн артист | 
Он артист | Уый у артист | 
Я архитектор | Æз дæн архитектор | 
Он архитектор | Уый у архитектор | 
Я врач | Æз дæн дохтыр | 
Он врач | Уый у дохтыр | 
Я фермер | Æз дæн фермер | 
Он фермер | Уый у фермер | 
Я механик | Æз дæн механик | 
Он механик | Уый у механик | 
Я музыкант | Æз дæн музыкант | 
Он музыкант | Уый у музыкант | 
Я учитель | Æз дæн ахуыргæнæг | 
Он учитель | Уый у ахуыргæнæг | 
Я работаю на заводе | Æз кусын заводы | 
Он работает на заводе | уый кусы заводы | 
Я работаю на фабрике | Æз кусын фабрикæйы | 
Он работает на фабрике | уый кусы фабрикæйы | 
Я работаю в больнице | Æз кусын рынчындоны | 
Он работает в больнице | уый кусы рынчындоны | 
Я работаю в школе | Æз кусын скъолайы | 
Он работает в школе | уый кусы скъолайы |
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

