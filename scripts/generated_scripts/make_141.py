import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "64. Ч.22. Билет"
audio_file = "64. Ч.22. Билет.mp3"

raw_data = """
Есть ли у вас предварительная продажа билетов? | Рагацау уæм билеттæ уæй кæнынц? | 
Дай мне один билет в амфитеатр | Иу билет-ма мын авæр амфитеатрмæ | 
Дай мне два билета в амфитеатр | дыууæ билеты-ма мын авæр амфитеатрмæ | 
Дай мне три билета в амфитеатр | æртæ билеты-ма мын авæр амфитеатрмæ | 
Дай мне четыре билета в амфитеатр | цыппар билеты-ма мын авæр амфитеатрмæ | 
Дай мне один билет в партер | Иу билет-ма мын авæр партермæ | 
Дай мне два билета в партер | дыууæ билеты-ма мын авæр партермæ | 
Дай мне три билета в партер | æртæ билеты-ма мын авæр партермæ | 
Дай мне четыре билета в партер | цыппар билеты-ма мын авæр партермæ | 
Дай мне один билет в ложу | Иу билет-ма мын авæр ложæмæ | 
Дай мне два билета в ложу | дыууæ билеты-ма мын авæр ложæмæ | 
Дай мне три билета в ложу | æртæ билеты-ма мын авæр ложæмæ | 
Дай мне четыре билета в ложу | цыппар билеты-ма мын авæр ложæмæ | 
Дай мне один билет на бельэтаж | Иу билет-ма мын авæр бельэтажмæ | 
Дай мне два билета на бельэтаж | дыууæ билеты-ма мын авæр бельэтажмæ | 
Дай мне три билета на бельэтаж | æртæ билеты-ма мын авæр бельэтажмæ | 
Дай мне четыре билета на бельэтаж | цыппар билеты-ма мын авæр бельэтажмæ | 
Дай мне один билет на балкон | Иу билет-ма мын авæр балкъонмæ | 
Дай мне два билета на балкон | дыууæ билеты-ма мын авæр балкъонмæ | 
Дай мне три билета на балкон | æртæ билеты-ма мын авæр балкъонмæ | 
Дай мне четыре билета на балкон | цыппар билеты-ма мын авæр балкъонмæ | 
Пожалуйста, дай нам места получше | Дæ хорзæхæй, хуыздæр бынæттæ нын ратт | 
Сколько стоит билет? | Цæй аргъ у билет? | 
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

