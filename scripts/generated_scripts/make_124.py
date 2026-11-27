import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "64. Ч.4. Ансамбль"
audio_file = "64. Ч.4. Ансамбль.mp3"

raw_data = """
Я хочу послушать концерт осетинской народной музыки | Мæн фæнды байхъусын ирон адæмон музыкæйы концертмæ | 
Я хочу послушать концерт произведений осетинских композиторов | Мæн фæнды байхъусын ирон композиторты уацмысты концертмæ | 
Я хочу послушать концерт классической музыки | Мæн фæнды байхъусын классикон музыкæйы концертмæ | 
Я хочу послушать концерт самодеятельного коллектива института | Мæн фæнды байхъусын институты хихъæппæрисадон коллективы концертмæ | 
Я хочу послушать концерт самодеятельного коллектива фабрики | Мæн фæнды байхъусын фабрикæйы хихъæппæрисадон коллективы концертмæ | 
Я хочу послушать концерт самодеятельного коллектива колхоза | Мæн фæнды байхъусын колхозы хихъæппæрисадон коллективы концертмæ | 
Пойдем сегодня на концерт | Цом абон концертмæ | 
Пойдем завтра на концерт | Цом райсом концертмæ | 
Где будет концерт? | Кæм уыдзæни концерт? | 
Мне нравится концерт | Мæн зæрдæмæ цæуы концерт | 
Мне очень нравится концерт | Мæн зæрдæмæ тынг цæуы концерт | 
Мне не нравится концерт | Мæн зæрдæмæ нæ цæуы концерт | 
Нам нравится концерт | мах зæрдæмæ цæуы концерт | 
Нам очень нравится концерт | мах зæрдæмæ тынг цæуы концерт | 
Нам не нравится концерт | мах зæрдæмæ нæ цæуы концерт | 
Кто поет? Кто ему аккомпанирует? | Чи зары? Цæгъдгæ та йын чи кæны? | 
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

