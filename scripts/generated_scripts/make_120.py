import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "63. Ч.1. Подарки"
audio_file = "63. Ч.1. Подарки.mp3"

raw_data = """
Подбери мне подарок для девушки | Чызгæн-ма мын лæварæн исты равзар | 
Подбери мне подарок для парня | Лæппуйæн-ма мын лæварæн исты равзар | 
Подбери мне подарок для молодой женщины | Æрыгон сылгоймагæн-ма мын лæварæн исты равзар | 
Подбери мне подарок для пожилой женщины | Ацæргæ сылгоймагæн-ма мын лæварæн исты равзар | 
Подбери мне подарок для мужчины средних лет | Рæстæмбискары нæлгоймагæн-ма мын лæварæн исты равзар | 
Я хочу купить подарок подороже | Мæн фæнды зынаргъдæр лæвар балхæнын | 
Я хочу купить подарок подешевле | Мæн фæнды асламдæр лæвар балхæнын | 
Как ты думаешь, этот подарок подойдет для школьника? | Куыд дæм кæсы, ацы лæвар скъоладзауы аккаг у? | 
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

