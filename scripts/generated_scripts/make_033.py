import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "33. Турбаза"
audio_file = "33. Турбаза.mp3"

raw_data = """
Есть ли здесь турбаза? | Турбазæ ис ам? | 
Где здесь турбаза? | Турбазæ кæм ис ам? | 
Есть ли здесь пансионат? | пансионат ис ам? | 
Где здесь пансионат? | пансионат кæм ис ам? | 
Как туда проехать? | Куыд бацыдæуа уырдæм? | 
Как туда пройти? | Куыд бацыдæуа уырдæм? | 
Есть ли места на турбазе? | Турбазæйы бынæттæ ис? | 
Я хочу остановиться на турбазе | Мæн фæнды турбазæйы æрфысым кæнын | 
Мы хотим остановиться на турбазе | мах фæнды турбазæйы æрфысым кæнын | 
Сколько в Осетии турбаз? Где они находятся? | Ирыстоны цал турбазæйы ис? Кæмыты сты? | 
Где здесь можно переночевать? | Ам кæм ис æхсæвиуат æркæнæн? | 
Не проводишь меня к ним? | Нæ мæ бахæццæ кæндзынæ уыдонмæ? | 
Не проводишь меня туда? | Нæ мæ бахæццæ кæндзынæ уырдæм? | 
Можно у вас переночевать? | Æхсæвиуат бакæнæн уæм ис? | 
Можете вы разместить человек пять? | Иу-фондз адæймагæн уæм бынат нæ разындзæн? | 
Можете вы разместить человека три? | Иу-æртæ адæймагæн уæм бынат нæ разындзæн? | 
Можете вы разместить человека четыре? | Иу-цыппар адæймагæн уæм бынат нæ разындзæн? | 
Переночуй, пожалуйста, у меня | Мæнмæ бахсæвиуат кæн, табуафси | 
Переночуйте, пожалуйста, у меня | Мæнмæ бахсæвиуат кæнут, табуафси |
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

