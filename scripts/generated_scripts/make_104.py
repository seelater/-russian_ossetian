import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "60. Ч.4. Мебель"
audio_file = "60. Ч.4. Мебель.mp3"

raw_data = """
У вас есть шкаф? | Ис уæм скъапп? | 
Сколько стоит шкаф? | Цæй аргъ у скъапп? | 
У вас есть вешалка? | Ис уæм дзаума ауындзæн? | 
Сколько стоит вешалка? | Цæй аргъ у дзаума ауындзæн? | 
У вас есть диван? | Ис уæм диван? | 
Сколько стоит диван? | Цæй аргъ у диван? | 
У вас есть зеркало? | Ис уæм айдæн? | 
Сколько стоит зеркало? | Цæй аргъ у айдæн? | 
У вас есть кровать? | Ис уæм сынтæг? | 
Сколько стоит кровать? | Цæй аргъ у сынтæг? | 
У вас есть круглый стол? | Ис уæм тымбыл стъол? | 
Сколько стоит круглый стол? | Цæй аргъ у тымбыл стъол? | 
У вас есть письменный стол? | Ис уæм фыссæн стъол? | 
Сколько стоит письменный стол? | Цæй аргъ у фыссæн стъол? | 
У вас есть мягкие стулья? | Ис уæм фæлмæн бандæттæ? | 
Сколько стоят мягкие стулья? | Цæй аргъ сты фæлмæн бандæттæ? | 
У вас есть венские стулья? | Ис уæм къæлæтджын бандæттæ? | 
Сколько стоят венские стулья? | Цæй аргъ сты къæлæтджын бандæттæ? | 
Диван стоит семь тысяч рублей | Диван у авд мин сомы аргъ | 
Кресло стоит семь тысяч рублей | кресло у авд мин сомы аргъ | 
Диван стоит пять тысяч рублей | Диван у фондз мин сомы аргъ | 
Кресло стоит пять тысяч рублей | кресло у фондз мин сомы аргъ | 
Где у вас делают мебель? | Уаты дзаума уæм кæм кæнынц? | 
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

