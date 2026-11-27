import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "54. Ч.1. Ресторан, буфет, столовая"
audio_file = "54. Ч.1. Ресторан, буфет, столовая.mp3"

raw_data = """
Есть ли здесь поблизости буфет? | Ардæм хæстæг буфет ис? | 
Есть ли здесь поблизости ресторан? | Ардæм хæстæг ресторан ис? | 
Есть ли здесь поблизости столовая? | Ардæм хæстæг хæрæндон ис? | 
У нас есть буфет | махмæ буфет ис | 
У нас есть ресторан | махмæ ресторан ис | 
У нас есть столовая | махмæ хæрæндон ис | 
Где готовят здесь осетинские блюда? | Кæм цæттæ кæнынц ам ирон хæринæгтæ? | 
Я еще никогда не ел осетинские кушанья | Æз никуыма бахордтон ирон хæринæгтæ | 
Когда открывается ресторан? | Кæд байгом вæййы ресторан? | 
Когда открывается столовая? | Кæд байгом вæййы хæрæндон? | 
Когда открывается буфет? | Кæд байгом вæййы буфет? | 
До какого часа работает ресторан? | цал сахатмæ кусы ресторан? | 
До какого часа работает столовая? | цал сахатмæ кусы хæрæндон? | 
До какого часа работает буфет? | цал сахатмæ кусы буфет? | 
Пойдемте в ресторан | Цомут ресторанмæ | 
Пойдемте в столовую | Цомут хæрæндонмæ | 
Пойдемте в буфет | Цомут буфетмæ | 
Приглашаю вас в ресторан | хонын уæ ресторанмæ | 
Приглашаю вас в столовую | хонын уæ хæрæндонмæ | 
Приглашаю вас в буфет | хонын уæ буфетмæ | 
Этот стол не занят? | Ацы стъол ахст нæу? | 
Этот стул не занят? | Ацы бандон ахст нæу? | 
Можно с тобой сесть? | Демæ сбадын æмбæлы? | 
Можно с вами сесть? | уемæ сбадын æмбæлы? | 
Пожалуйста, садись | Табуафси, сбад | 
Пожалуйста, садитесь | Табуафси, сбадут | 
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

