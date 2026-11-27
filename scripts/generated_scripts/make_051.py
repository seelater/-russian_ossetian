import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "50. Ч. 2. Заблудиться"
audio_file = "50. Ч. 2. Заблудиться.mp3"

raw_data = """
Я заблудился | Æз фæдзæгъæл дæн | 
Мы заблудились | мах фæдзæгъæл стæм | 
Покажи мне дорогу в село | Бацамон-ма мын фæндаг хъæумæ | 
Покажи мне дорогу в город | Бацамон-ма мын фæндаг горæтмæ | 
Покажи мне дорогу в гостиницу | Бацамон-ма мын фæндаг уазæгдонмæ | 
Покажи нам дорогу в село | Бацамон-ма нын фæндаг хъæумæ | 
Покажи нам дорогу в город | Бацамон-ма нын фæндаг горæтмæ | 
Покажи нам дорогу в гостиницу | Бацамон-ма нын фæндаг уазæгдонмæ | 
Покажи мне, где школа | Бацамон-ма мын, кæм ис скъола | 
Покажи мне, где институт | Бацамон-ма мын, кæм ис институт | 
Покажи мне, где магазин | Бацамон-ма мын, кæм ис дукани | 
Покажи мне, где родник | Бацамон-ма мын, кæм ис суадон | 
Покажи нам, где школа | Бацамон-ма нын, кæм ис скъола | 
Покажи нам, где институт | Бацамон-ма нын, кæм ис институт | 
Покажи нам, где магазин | Бацамон-ма нын, кæм ис дукани | 
Покажи нам, где родник | Бацамон-ма нын, кæм ис суадон | 
Я нездешний, не знаю местности | Æз ардыгон нæ дæн, амы бынæттæ нæ зонын |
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

