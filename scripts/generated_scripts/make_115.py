import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "62. Ч.1. Одежда"
audio_file = "62. Ч.1. Одежда.mp3"

raw_data = """
Дай мне дамское белье | Авæр-ма мын сылгоймаджы мидæггаг дзауматæ | 
Покажи мне дамское белье | Равдис-ма мæм сылгоймаджы мидæггаг дзауматæ | 
Дай мне детское белье | Авæр-ма мын сывæллоны мидæггаг дзауматæ | 
Покажи мне детское белье | Равдис-ма мæм сывæллоны мидæггаг дзауматæ | 
Какая красивая ночная сорочка | Цы рæсугъд у ацы æхсæвхуыссæн хæдон | 
Какая красивая кофточка | Цы рæсугъд у ацы кофтæ | 
Я хочу купить черный костюм | Мæн фæнды балхæнын сау костюм | 
По-моему, тебе больше пойдет коричневый костюм | Мæнмæ гæсгæ дыл морæ костюм хуыздæр фидаудзæн | 
Можно примерить это пальто? | Ацы пальто мæ уæлæ акæнон? | 
Покажите мне вон то белое платье | Равдис-ма мæм уартæ уыцы урс къаба | 
Покажите мне вон то синее платье | Равдис-ма мæм уартæ уыцы цъæх къаба | 
Покажите мне вон то красное платье | Равдис-ма мæм уартæ уыцы сырх къаба | 
Покажите мне вон то шерстяное платье | Равдис-ма мæм уартæ уыцы тæбын къаба | 
Сколько стоят рабочие брюки? | Цæй аргъ у кусæн хæлаф? | 
Сколько стоит шелковая сорочка? | Цæй аргъ у зæлдаг хæдон? | 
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

