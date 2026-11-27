import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "44. Времена года"
audio_file = "44. Времена года.mp3"

raw_data = """
Из времен года мне больше всего нравится зима | Афæдзы афонтæй мæ зæрдæмæ тынгдæр цæуы зымæг | 
Из времен года мне больше всего нравится весна | Афæдзы афонтæй мæ зæрдæмæ тынгдæр цæуы уалдзæг | 
Из времен года мне больше всего нравится лето | Афæдзы афонтæй мæ зæрдæмæ тынгдæр цæуы сæрд | 
Из времен года мне больше всего нравится осень | Афæдзы афонтæй мæ зæрдæмæ тынгдæр цæуы фæззæг | 
У вас зима бывает холодная? | Уазал зымæг уæм вæййы? | 
Нет | Нæ | 
Снега выпадает много? | Бирæ мит æруары? | 
Сколько месяцев длится зима? | Цал мæйы ахæссы зымæг? | 
Сейчас ранняя весна | Ныртæккæ у рагуалдзæг | 
Как красиво весеннее утро в горах! | Цы рæсугъд у уалдзыгон райсом хæхты! | 
Лето у вас дождливое? | Сæрд уæм уарынджын вæййы? | 
Дожди чаще выпадают в предгорьях | Уарынтæ арæхдæр вæййы хохрæбынты | 
Как хорошо в летний день отдохнуть в тени деревьев | Куыд хорз у сæрдыгон бон бæлæсты бын сатæджы баулæфын | 
Полезно провести лето в горах | Пайда у сæрд хæхты арвитын | 
Горный воздух — бальзам для человека | Хæххон уæлдæф адæймагæн æвдадзы хос у | 
Наступила золотая осень | Ралæууыд сыгъзæрин фæззæг | 
Как я не люблю осенние моросящие дожди | Куыд нæ уарзын æз фæззыгон сæлфынæг къæвдатæ |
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

