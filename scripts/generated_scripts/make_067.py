import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "52. Фотография, фототовары"
audio_file = "52. Фотография, фототовары.mp3"

raw_data = """
Где живет фотограф? | Хуызисæг кæм цæры? | 
Я хочу сфотографироваться | Мæн фæнды мæ хуыз сисын | 
Мы хотим сфотографироваться | мах фæнды нæ хуыз сисын | 
Пожалуйста, как ты хочешь сфотографироваться? | Табуафси, куыд дæ фæнды дæ хуыз сисын? | 
Пожалуйста, как вы хотите сфотографироваться? | Табуафси, куыд уæ фæнды уæ хуыз сисын? | 
Сфотографируй меня в полный рост | Сис-ма мын мæ хуыз къахæй сæрмæ | 
Сфотографируй меня в пол-роста | Сис-ма мын мæ хуыз астæуæй уæлæмæ | 
Сфотографируй меня сидя | Сис-ма мын мæ хуыз бадгæйæ | 
Сфотографируй нас в полный рост | Сис-ма нын нæ хуыз къахæй сæрмæ | 
Сфотографируй нас в пол-роста | Сис-ма нын нæ хуыз астæуæй уæлæмæ | 
Сфотографируй нас сидя | Сис-ма нын нæ хуыз бадгæйæ | 
Когда будут готовы фотокарточки? | Къамтæ цæттæ кæд уыдзысты? | 
Ты умеешь фотографировать? | Хуыз исын зоныс? | 
Стань так, я тебя сфотографирую | Афтæ слæуу, æз дын дæ хуыз сисон | 
Стань так, я вас сфотографирую | Афтæ слæуу, æз уын уæ хуыз сисон | 
Станьте так, я тебя сфотографирую | Афтæ слæуут, æз дын дæ хуыз сисон | 
Станьте так, я вас сфотографирую | Афтæ слæуут, æз уын уæ хуыз сисон | 
Подари мне на память свою фотографию | Зæрдыл дарынæн-ма мын дæ къам балæвар кæн | 
Дарю тебе на память свою фотографию | Зæрдыл дарынæн дын мæ къам лæвар кæнын | 
Мне нужно купить пленку | Мæн хъæуы балхæнын пленкæ | 
Где здесь можно приобрести фототовары? | Кæм балхæнæн ис ам хуызисæн дзауматæ? |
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

