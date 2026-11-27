import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "51. Ч.8. Парикмахерская"
audio_file = "51. Ч.8. Парикмахерская.mp3"

raw_data = """
Где здесь парикмахерская? | Ам хилдасæн кæм и? | 
Я хочу побриться | Мæн фæнды мæхи ныддасын | 
Я хочу постричься | Мæн фæнды мæ сæр алвынын | 
Нет ли у тебя бритвы? | Сæрдасæн дæм нæй? | 
Нет ли у вас бритвы? | Сæрдасæн уæм нæй? | 
Постриги мне волосы короче | Мæ сæрыхъуынтæ-ма мын алвын цыбырдæр | 
Постриги мне волосы не очень коротко | Мæ сæрыхъуынтæ-ма мын алвын æгæр цыбыр куыд нæ уой, афтæ | 
Дай мне, пожалуйста, ножницы | Хæсгард-ма мын авæр, дæ хорзæхæй | 
Дай мне, пожалуйста, машинку | Машинкæ-ма мын авæр, дæ хорзæхæй | 
Я хочу покрасить волосы | Мæн фæнды мæ дзыккутæ сахорын | 
Я хочу завить волосы | Мæн фæнды мæ дзыккутæ скъæбæлдзыг кæнын | 
Дай мне зеркало | Айдæн-ма мын авæр | 
Дай мне расческу | сæрвасæн-ма мын авæр | 
Мне нужно сделать маникюр | Мæн хъæуы маникюр скæнын | 
У вас есть косметический кабинет? | Косметикон кабинет уæм ис? |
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

