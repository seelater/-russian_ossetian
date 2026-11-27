import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "37. Возраст"
audio_file = "37. Возраст.mp3"

raw_data = """
Сколько тебе лет? | Цал азы дыл цæуы? | 
Мне двадцать лет | Мæныл цæуы дыууын азы | 
Мне двадцать пять лет | Мæныл цæуы дыууын фондз азы | 
Какого ты года рождения? | Кæцы азы гуырд дæ? | 
Я родился в тысяча девятьсот тридцатом году | Æз райгуырдтæн мин фарастсæдæ æртынæм азы | 
Когда твой день рождения? | Кæд у дæ райгуырæн бон? | 
Мой день рождения завтра | Мæ райгуырæн бон у райсом | 
Мой день рождения 15 октября | Мæ райгуырæн бон у фынддæсæм октябры | 
Приглашаю тебя на день рождения | Мæ гуырæн боны куывдмæ дæ хонын | 
Приглашаю вас на день рождения | Мæ гуырæн боны куывдмæ уæ хонын | 
Спасибо, я приду обязательно | Бузныг, æз æнæмæнг бацæудзынæн | 
Благодарю, но я не могу | Бузныг, фæлæ мæ бон нæ бауыдзæн | 
Мы — ровесники | Мах æмгæрттæ стæм | 
Я старше тебя | Æз хистæр дæн дæуæй | 
Я немножко старше тебя | Æз чысыл хистæр дæн дæуæй | 
Я моложе тебя | Æз кæстæр дæн дæуæй | 
Я немножко моложе тебя | Æз чысыл кæстæр дæн дæуæй |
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

