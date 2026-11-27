import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "49. Погода"
audio_file = "49. Погода.mp3"

raw_data = """
Какая сегодня погода? | Абон цавæр рæстæг у? | 
Сегодня хорошая погода | Абон хорз бон скодта | 
Сегодня плохая погода | Абон æвзæр бон скодта | 
Сегодня жарко | Абон æнтæф бон у | 
Сегодня холодно | Абон уазал бон у | 
Сегодня душно | Абон æнуд бон у | 
Сегодня дождь | Абон уаргæ бон у | 
Сегодня туман | Абон мигъ бон у | 
Сегодня ветер | Абон дымгæ бон у | 
Ты слушал сводку о погоде? | Рæстæджы сводкæмæ хъуыстай? | 
Какая завтра будет погода? | Цавæр рæстæг уыдзæн райсом? | 
Завтра будет дождь | Райсом уыдзæни уарын | 
Завтра будет дождь во второй половине дня | Райсом уыдзæни уарын боны дыккаг æмбисы | 
Завтра будет снег | Райсом уыдзæни мит | 
Завтра будет снег в первой половине дня | Райсом уыдзæни мит боны фыццаг æмбисы | 
Завтра будет двадцать восемь градусов тепла | Райсом уыдзæни дыууын аст градусы хъарм | 
Завтра будет двадцать восемь градусов мороза | Райсом уыдзæни дыууын аст градусы уазал | 
Какая сегодня чудесная погода! | Абон цы диссаджы бон скодта! | 
Погода в горах изменчива | Рæстæг хæхты иваг у | 
Погода здесь изменчива | Рæстæг ам иваг у |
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

