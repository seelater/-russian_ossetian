import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "15. Приглашение"
audio_file = "15. Приглашение.mp3"

raw_data = """
Войди | Мидæмæ рацу |
Войдите | Мидæмæ рацæут |
Проходи, пожалуйста | Дæ хорзæхæй, рахиз | в сторону говорящего
Проходите, пожалуйста | Уæ хорзæхæй, рахизут | в сторону говорящего
Сними свой плащ | Дæ плащ ралас |
Сними свою куртку | Дæ къуырткæ ралас |
Сними свое пальто | Дæ палто ралас |
Садись, пожалуйста | Сбад, дæ хорзæхæй |
Садитесь, пожалуйста | Сбадут, уæ хорзæхæй |
Кушай, пожалуйста | Ахæр, дæ хорзæхæй |
Кушайте, пожалуйста | Ахæрут, уæ хорзæхæй |
Пойдем со мной | Цом мемæ |
Пойдемте с нами | Цомут немæ |
Приходи ко мне | Æрбацу-ма мæм |
Приходите к нам | Æрбацæут-ма нæм |
Я приглашаю тебя домой | Æз дæ хонын нæхимæ |
Я приглашаю тебя позавтракать | Æз дæ хонын аходæн хæрынмæ |
Я приглашаю тебя пообедать | Æз дæ хонын сихор хæрынмæ |
Я приглашаю тебя поужинать | Æз дæ хонын æхсæвæр хæрынмæ |
Я приглашаю тебя в кино | Æз дæ хонын киномæ |
Я приглашаю тебя в театр | Æз дæ хонын театрмæ |
Мы приглашаем вас | Мах уæ хонæм |
Пойдем потанцуем | Цом акафæм |
Пойдемте потанцуем | Цомут акафæм |
Пойдем на улицу | Цом уынгмæ |
Пойдемте на улицу | Цомут уынгмæ |
Пойдем во двор | Цом кæртмæ |
Пойдемте во двор | Цомут кæртмæ |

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

