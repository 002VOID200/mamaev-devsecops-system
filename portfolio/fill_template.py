from docx import Document
from pptx import Presentation

# --- ПАСПОРТ ---
doc = Document("Shablon_pasporta.docx")

REPL = {
    "ЭКОВЫВОЗ: СИСТЕМА ПРИЁМА ЗАЯВОК НА ВЫВОЗ КРУПНОГАБАРИТНОГО МУСОРА ИЗ ТРЁХ СЕРВИСОВ ЗА API GATEWAY":
        "ПЛАТНАЯ ПАРКОВКА: СИСТЕМА ИЗ ТРЁХ СЕРВИСОВ ЗА API GATEWAY",
    "Алиев Руслан Магомедович (образец)": "Мамаев Исмаил Исламович",
    "ЗП0.24 (образец), 3 курс": "ЗП2.24, 3 курс",
    "3203.ВДО.F.26О Введение в DevSecOps": "3203.ВДО.F260 Введение в DevSecOps",
    "управляющая компания жилого комплекса, г. Махачкала (условно)":
        "управляющая компания (условно)",
}

def rep_par(p):
    full = p.text
    for old, new in REPL.items():
        full = full.replace(old, new)
    if full != p.text:
        for r in p.runs:
            r.text = ""
        if p.runs:
            p.runs[0].text = full
        else:
            p.add_run(full)

for p in doc.paragraphs:
    rep_par(p)
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                rep_par(p)

doc.save("Pasport_proekta_Mamaev.docx")
print("OK: Pasport_proekta_Mamaev.docx")

# --- ПРЕЗЕНТАЦИЯ ---
prs = Presentation("Shablon_prezentatsii.pptx")

SREPL = {
    "ЭкоВывоз": "Платная парковка",
    "ЭКОВЫВОЗ": "ПЛАТНАЯ ПАРКОВКА",
    "Алиев Руслан Магомедович": "Мамаев Исмаил Исламович",
    "ЗП0.24": "ЗП2.24",
}

def rep_tf(tf):
    for p in tf.paragraphs:
        for run in p.runs:
            for old, new in SREPL.items():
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
print("OK: Prezentatsiya_Mamaev.pptx")
