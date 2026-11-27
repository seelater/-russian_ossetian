import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "34. Экскурсия"
audio_file = "34. Экскурсия.mp3"

raw_data = """
Мы хотим осмотреть город | Мах фæнды горæт фенын | 
Мы хотим осмотреть это ущелье | Мах фæнды ацы ком фенын | 
Мы хотим осмотреть аул | Мах фæнды хъæу фенын | 
Мы хотим осмотреть музеи | Мах фæнды музейтæ фенын | 
Мы хотим осмотреть здешние примечательные места | Мах фæнды амы зынгæдæр бынæттæ фенын | 
Вы не расскажете нам о вашем городе? | Нæ нын радзурдзынæ уæ горæты тыххæй? | 
Вы не расскажете нам о вашем селе? | Нæ нын радзурдзынæ уæ хъæуы тыххæй? | 
Вы не расскажете нам о вашем народе? | Нæ нын радзурдзынæ уæ адæмы тыххæй? | 
Вы не расскажете нам о вашем районе? | Нæ нын радзурдзынæ уæ районы тыххæй? | 
Вы не расскажете нам о вашей республике? | Нæ нын радзурдзынæ уæ республикæйы тыххæй? | 
Кто нас поведет? | Чи нæ ахондзæн? | 
Мы поедем на машине или пойдем пешком? | Машинæйы цæуæм æви фистæгæй? | 
Сколько времени займет экскурсия? | Цас рæстæг ахæсдзæн экскурси? | 
Когда мы вернемся обратно? | Кæд æрыздæхдзыстæм фæстæмæ? | 
Скажи, что это такое? | Зæгъ-ма, ай цы у? | 
Расскажи нам об этом подробней | Уыдæтты тыххæй-ма нын лæмбынæгдæр радзур | 
На экскурсии мы видели много интересного | Экскурсийы мах бирæ диссæгтæ федтам |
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

