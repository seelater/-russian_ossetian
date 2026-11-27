import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "62. Ч.2. Галантерея"
audio_file = "62. Ч.2. Галантерея.mp3"

raw_data = """
Дай мне две катушки черных ниток | Дыууæ къæбæлы-ма мын сау æндах авæр | 
Дай мне три катушки черных ниток | æртæ къæбæлы-ма мын сау æндах авæр | 
Дай мне две катушки белых ниток | Дыууæ къæбæлы-ма мын урс æндах авæр | 
Дай мне три катушки белых ниток | æртæ къæбæлы-ма мын урс æндах авæр | 
Покажи мне мужские носовые платки | Фенын-ма мын кæн нæлгоймаджы къухмæрзæнтæ | 
Покажи мне белые пуговицы | Фенын-ма мын кæн урс цæппæртæ | 
Покажи мне черные пуговицы | Фенын-ма мын кæн сау цæппæртæ | 
Покажи мне маленькие пуговицы | Фенын-ма мын кæн гыццыл цæппæртæ | 
Покажи мне большие пуговицы | Фенын-ма мын кæн стыр цæппæртæ | 
Покажи мне чулки простые | Фенын-ма мын кæн хуымæтæг цъындатæ | 
Покажи мне чулки капроновые | Фенын-ма мын кæн капрон цъындатæ | 
Покажи мне чулки нейлоновые | Фенын-ма мын кæн нейлон цъындатæ | 
Покажи мне чулки потемней | Фенын-ма мын кæн тардæр цъындатæ | 
Покажи мне чулки посветлей | Фенын-ма мын кæн фæлурсдæр цъындатæ | 
Покажи мне косынку | Фенын-ма мын кæн сæрбæттæн | 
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

