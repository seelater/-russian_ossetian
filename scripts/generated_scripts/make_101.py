import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "60. Ч.1. Аудио, видеокассеты, CD"
audio_file = "60. Ч.1. Аудио, видеокассеты, CD.mp3"

raw_data = """
У вас есть компакт-диски? | Компакт-дисктæ уæм ис? | 
У вас есть кассеты? | кассетæтæ уæм ис? | 
Какие у вас компакт-диски с осетинской музыкой? | Ирон музыкæйы компакт-дискæ уæм цавæртæ ис? | 
Какие у вас кассеты с осетинской музыкой? | Ирон музыкæйы кассетæтæ уæм цавæртæ ис? | 
Подбери мне, пожалуйста, несколько компакт-дисков с осетинской музыкой | Равзар-ма мын, дæ хорзæхæй, иу къорд компакт-дискы ирон музыкæимæ | 
Подбери мне, пожалуйста, несколько кассет с осетинской музыкой | Равзар-ма мын, дæ хорзæхæй, иу къорд кассетæйы ирон музыкæимæ | 
Я больше люблю песни, танцевальную музыку | Æз фылдæр уарзын зарджытæ, кафыны музыкæ | 
Я больше люблю песни, симфоническую музыку | Æз фылдæр уарзын зарджытæ, симфонион музыкæ | 
Я больше люблю песни, оперную музыку | Æз фылдæр уарзын зарджытæ, оперон музыкæ | 
Я больше люблю песни, народную музыку | Æз фылдæр уарзын зарджытæ, адæмон музыкæ | 
Какие у вас есть фильмы с DVD-формате об истории Осетии? | Цавæр фильмитæ уæм ис Ирыстоны историйы тыххæй? | 
Какие у вас есть фильмы с DVD-формате о природе Осетии? | Цавæр фильмитæ уæм ис Ирыстоны æрдзы тыххæй? | 
Не хочешь ли прослушать компакт-диск? | Ацы компакт-дискмæ байхъусын дæ нæ фæнды? | 
Не хочешь ли посмотреть компакт-диск? | Ацы компакт-дискмæ бакæсын дæ нæ фæнды? | 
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

