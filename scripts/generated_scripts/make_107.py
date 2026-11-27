import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "61. Ч.3. Вино, напитки"
audio_file = "61. Ч.3. Вино, напитки.mp3"

raw_data = """
Какие вина у вас есть? | Цавæр сæнтæ уæм ис? | 
Дай мне бутылку кагора | Кагоры авг-ма мын авæр | 
Дай мне две бутылки кагора | Кагоры дыууæ авджы-ма мын авæр | 
Дай мне три бутылки кагора | Кагоры æртæ авджы-ма мын авæр | 
Дай мне бутылку ликера | Ликеры авг-ма мын авæр | 
Дай мне две бутылки ликера | Ликеры дыууæ авджы-ма мын авæр | 
Дай мне три бутылки ликера | Ликеры æртæ авджы-ма мын авæр | 
Дай мне бутылку шампанского | Шампанскийы авг-ма мын авæр | 
Дай мне две бутылки шампанского | Шампанскийы дыууæ авджы-ма мын авæр | 
Дай мне три бутылки шампанского | Шампанскийы æртæ авджы-ма мын авæр | 
Не нужно ли тебе разливного вина? | Боцкъайы сæн дæ нæ хъæуы? | 
Водку я не пью | Водкæ æз нæ нуазын... | 
Неплохо было бы выпить лимонада | Æвзæр нæ уаид лимонад бануазын | 
Неплохо было бы выпить пива | Æвзæр нæ уаид бæгæны бануазын | 
Неплохо было бы выпить ситро | Æвзæр нæ уаид ситро бануазын | 
Неплохо было бы выпить минеральной воды | Æвзæр нæ уаид минералон дон бануазын | 
Пойдем, я тебя угощу свежим осетинским пивом | Цом, æз дæ ногконд ирон бæгæныйæ хорз фенон | 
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

