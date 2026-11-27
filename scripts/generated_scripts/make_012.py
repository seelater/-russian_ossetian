import os
import csv

OUT_DIR = os.path.expanduser("~/komp_ling/results")
TEXT_DIR = os.path.expanduser("~/komp_ling/text")

section_name = "12. Извинение"
audio_file = "12. Извинение.mp3"

raw_data = """
Извини, пожалуйста | Бахатыр кæн, дæ хорзæхæй |
Извините, пожалуйста | Бахатыр кæнут, уæ хорзæхæй |
Прости мне мое плохое произношение | Бахатыр мын кæн, иронау хорз кæй нæ дзурын, уый |
Простите мне мое плохое произношение | Бахатыр мын кæнут, иронау хорз кæй нæ дзурын, уый |
Прости, я ошибся | Бахатыр кæн, æз фæрæдыдтæн |
Простите, я ошибся | Бахатыр кæнут, æз фæрæдыдтæн |
Прости, мы ошиблись | Бахатыр кæн, мах фæрæдыдыстæм |
Простите, мы ошиблись | Бахатыр кæнут, мах фæрæдыдыстæм |
Прости, что опоздал | Бахатыр кæн, кæй байрæджы кодтон, уый тыххæй |
Простите, что опоздал | Бахатыр кæнут, кæй байрæджы кодтон, уый тыххæй |
Прости, что опоздали | Бахатыр кæн, кæй байрæджы кодтам, уый тыххæй |
Простите, что опоздали | Бахатыр кæнут, кæй байрæджы кодтам, уый тыххæй |
Прости, я перебью тебя | Бахатыр кæн, дæ дзырд дын исын |
Простите, я перебью тебя | Бахатыр кæнут, дæ дзырд дын исын |
Прости, но я думаю иначе | Бахатыр кæн, фæлæ æз æндæр хуызы хъуыды кæнын |
Простите, но я думаю иначе | Бахатыр кæнут, фæлæ æз æндæр хуызы хъуыды кæнын |
Прости, но мы думаем иначе | Бахатыр кæн, фæлæ мах æндæр хуызы хъуыды кæнæм |
Простите, но мы думаем иначе | Бахатыр кæнут, фæлæ мах æндæр хуызы хъуыды кæнæм |
Очень жаль | Тынг хъыгаг у |
Извини, но это не так | Бахатыр кæн, фæлæ уый афтæ нæу |
Извините, но это не так | Бахатыр кæнут, фæлæ уый афтæ нæу |
Прости, я не смогу | Бахатыр кæн, мæ бон нæ бауыдзæн |
Простите, я не смогу | Бахатыр кæнут, мæ бон нæ бауыдзæн |
Прости, мы не сможем | Бахатыр кæн, нæ бон нæ бауыдзæн |
Простите, мы не сможем | Бахатыр кæнут, нæ бон нæ бауыдзæн |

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

