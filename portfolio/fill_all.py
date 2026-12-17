from docx import Document
from docx.shared import Pt

doc = Document("Pasport_proekta_Mamaev.docx")

# 1. Замены заглушек и данных
REPL = {
    "[НАЗВАНИЕ СИСТЕМЫ]": "ПЛАТНАЯ ПАРКОВКА",
    "[Фамилия Имя Отчество]": "Мамаев Исмаил Исламович",
    "[3П1.24 / 3П2.24 / 3П3.24], 3 курс": "ЗП2.24, 3 курс",
    "3203.ВДО.F.26О Введение в DevSecOps": "3203.ВДО.F260 Введение в DevSecOps",
    "[организация из вашей предметной области] (условно)":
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

def rep_cell(cell):
    for p in cell.paragraphs:
        rep_par(p)
    for t in cell.tables:
        for row in t.rows:
            for c in row.cells:
                rep_cell(c)

for p in doc.paragraphs:
    rep_par(p)
for t in doc.tables:
    for row in t.rows:
        for cell in row.cells:
            rep_cell(cell)

# 2. Удалить заглушки в квадратных скобках (абзацы, начинающиеся с [)
for p in list(doc.paragraphs):
    if p.text.strip().startswith("[") and p.text.strip().endswith("]"):
        p._element.getparent().remove(p._element)

# 3. Вставить текст из markdown после "Содержание" (если нужно)
with open("Pasport_proekta_Mamaev.md", "r", encoding="utf-8") as f:
    lines = f.read().split("\n")

# Найти параграф "Содержание"
paras = list(doc.paragraphs)
idx = None
for i, p in enumerate(paras):
    if "Содержание" in p.text:
        idx = i
        break

# Добавить заголовки/текст в конец документа
def add_heading(text, level):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(16 if level == 1 else 14)
    return p

# (опционально) можно не добавлять, если хочешь оставить шаблон как есть

doc.save("Pasport_proekta_Mamaev.docx")
print("OK: Pasport_proekta_Mamaev.docx")
