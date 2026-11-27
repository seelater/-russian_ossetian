import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "21. Язык"
audio_file = "21. Язык.mp3"

raw_data = """
Ты говоришь, понимаешь по-русски? | Ды уырыссагау дзурыс, æмбарыс? | 
Ты говоришь, понимаешь по-осетински? | Ды иронау дзурыс, æмбарыс? | 
Я не говорю по-осетински | Æз иронау дзурын нæ зонын | 
Я не говорю по-осетински, но немножко понимаю | Æз иронау дзурын нæ зонын, фæлæ чысыл æмбарын | 
Я плохо говорю по-осетински | Æз дзæбæх нæ дзурын иронау | 
Я плохо говорю по-осетински, но хорошо понимаю | Æз дзæбæх нæ дзурын иронау, фæлæ æмбаргæ хорз кæнын | 
Я не понимаю по-осетински | Æз иронау не 'мбарын | 
Я хочу научиться говорить по-осетински | Мæн фæнды иронау дзурын базонын | 
Мы хотим научиться говорить по-осетински | мах фæнды иронау дзурын базонын | 
Я хочу научиться читать по-осетински | Мæн фæнды иронау кæсын базонын | 
Мы хотим научиться читать по-осетински | мах фæнды иронау кæсын базонын | 
Я хочу научиться писать по-осетински | Мæн фæнды иронау фыссын базонын | 
Мы хотим научиться писать по-осетински | мах фæнды иронау фыссын базонын | 
Повтори, пожалуйста | Иу хатт-ма йæ зæгъ, дæ хорзæхæй | 
Что ты сказал? | Цы загътай? | 
Что он сказал? | Цы загъта? | 
Правильно ли я говорю? | Раст дзурын? | 
Нам нужен переводчик | Мах хъæуы тæлмацгæнæг | 
Пригласи, пожалуйста, переводчика | Æрбахон-ма, дæ хорзæхæй, тæлмацгæнæджы | 
Пригласите, пожалуйста, переводчика | Æрбахонут-ма, уæ хорзæхæй, тæлмацгæнæджы | 
Я тебя понял | Æз дæ бамбæрстон | 
Я вас понял | Æз уæ бамбæрстон | 
Мы тебя поняли | мах дæ бамбæрстам | 
Мы вас поняли | мах уæ бамбæрстам | 
Правильно ли я тебя понимаю? | Раст дæ бамбæрстон? | 
Правильно ли я вас понимаю? | Раст уæ бамбæрстон? | 
Правильно ли мы тебя понимаем? | Раст дæ бамбæрстам? | 
Правильно ли мы вас понимаем? | Раст уæ бамбæрстам? |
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

