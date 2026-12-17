from pptx import Presentation

prs = Presentation("Prezentatsiya_Mamaev.pptx")

REPL = {
    "[НАЗВАНИЕ СИСТЕМЫ]": "Платная парковка",
    "[Фамилия Имя Отчество]": "Мамаев Исмаил Исламович",
    "[3П1.24 / 3П2.24 / 3П3.24]": "ЗП2.24",
    "ЭкоВывоз": "Платная парковка",
    "ЭКОВЫВОЗ": "ПЛАТНАЯ ПАРКОВКА",
    "Алиев Руслан Магомедович": "Мамаев Исмаил Исламович",
    "ЗП0.24": "ЗП2.24",
    "вывоз мусора": "парковка",
    "мусора": "парковки",
    "крупногабаритного мусора": "автомобилей",
    "заявок на вывоз": "учёта стоянок",
}

def rep_tf(tf):
    for p in tf.paragraphs:
        for run in p.runs:
            for old, new in REPL.items():
                if old in run.text:
                    run.text = run.text.replace(old, new)

for slide in prs.slides:
    for shape in slide.shapes:
        if shape.has_text_frame:
            rep_tf(shape.text_frame)
        if shape.has_table:
            for row in shape.table.rows:
                for cell in row.cells:
                    rep_tf(cell.text_frame)

prs.save("Prezentatsiya_Mamaev.pptx")
print("OK: только текст заменён, структура не тронута")
