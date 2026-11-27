import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "24. Праздник"
audio_file = "24. Праздник.mp3"

raw_data = """
Сегодня праздник Первое мая | Абон у Фыццæгæм майы бæрæгбон | 
Завтра праздник Первое мая | райсом уыдзæн Фыццæгæм майы бæрæгбон | 
Скоро праздник Первое мая | тагъд уыдзæн Фыццæгæм майы бæрæгбон | 
Сегодня праздник Девятое мая | Абон у Фарæстæм майы бæрæгбон | 
Завтра праздник Девятое мая | райсом уыдзæн Фарæстæм майы бæрæгбон | 
Скоро праздник Девятое мая | тагъд уыдзæн Фарæстæм майы бæрæгбон | 
Сегодня праздник Восьмое марта | Абон у Æстæм мартъийы бæрæгбон | 
Завтра праздник Восьмое марта | райсом уыдзæн Æстæм мартъийы бæрæгбон | 
Скоро праздник Восьмое марта | тагъд уыдзæн Æстæм мартъийы бæрæгбон | 
Сегодня праздник Новый год | Абон у Ног азы бæрæгбон | 
Завтра праздник Новый год | райсом уыдзæн Ног азы бæрæгбон | 
Скоро праздник Новый год | тагъд уыдзæн Ног азы бæрæгбон | 
Как ты думаешь провести праздник? | Куыд арвитынвæнд кæныс бæрæгбон? | 
Я хочу праздник провести с тобой | Мæн фæнды бæрæгбон демæ арвитын | 
Я хочу праздник провести с вами | Мæн фæнды бæрæгбон уемæ арвитын | 
Я приглашаю тебя на праздник к себе, мой адрес... | Æз дæ бæрæгбоны хонын нæхимæ, мæ адрес... | 
Я приглашаю вас на праздник к себе, мой адрес... | Æз уæ бæрæгбоны хонын нæхимæ, мæ адрес... | 
Да здравствует Первое мая! | Æгас цæуæд Фыццæгæм май! | 
Да здравствует Девятое мая, День победы над фашизмом! | Æгас цæуæд Фарæстæм май, фашизмыл Уæлахизы бон! | 
Да здравствует Восьмое марта, Международный женский день! | Æгас цæуæд Æстæм мартъи, сылгоймæгты Æппæтдунеон бон! |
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

