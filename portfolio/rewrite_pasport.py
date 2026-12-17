from docx import Document
from docx.shared import Pt

doc = Document("Shablon_pasporta.docx")

TITLE_REPL = {
    "ЭКОВЫВОЗ: СИСТЕМА ПРИЁМА ЗАЯВОК НА ВЫВОЗ КРУПНОГАБАРИТНОГО МУСОРА ИЗ ТРЁХ СЕРВИСОВ ЗА API GATEWAY":
        "ПЛАТНАЯ ПАРКОВКА: СИСТЕМА ИЗ ТРЁХ СЕРВИСОВ ЗА API GATEWAY",
    "Алиев Руслан Магомедович (образец)": "Мамаев Исмаил Исламович",
    "ЗП0.24 (образец), 3 курс": "ЗП2.24, 3 курс",
    "3203.ВДО.F.26О Введение в DevSecOps": "3203.ВДО.F260 Введение в DevSecOps",
    "управляющая компания жилого комплекса, г. Махачкала (условно)":
        "управляющая компания (условно)",
}

def rep(p, mapping):
    full = p.text
    for old, new in mapping.items():
        full = full.replace(old, new)
    if full != p.text:
        for r in p.runs:
            r.text = ""
        if p.runs:
            p.runs[0].text = full
        else:
            p.add_run(full)

paras = list(doc.paragraphs)
idx = None
for i, p in enumerate(paras):
    if "Содержание" in p.text:
        idx = i
        break

for p in paras[:idx]:
    rep(p, TITLE_REPL)

if idx is not None:
    for p in paras[idx+1:]:
        p._element.getparent().remove(p._element)

for table in list(doc.tables):
    table._element.getparent().remove(table._element)

def heading(text, level):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(16 if level == 1 else 14 if level == 2 else 13)
    return p

with open("Pasport_proekta_Mamaev.md", "r", encoding="utf-8") as f:
    lines = f.read().split("\n")

i = 0
while i < len(lines):
    line = lines[i].rstrip()
    if not line.strip():
        i += 1
        continue
    if line.startswith("### "):
        heading(line[4:], 3); i += 1
    elif line.startswith("## "):
        heading(line[3:], 2); i += 1
    elif line.startswith("# "):
        heading(line[2:], 1); i += 1
    elif line.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(set(c) <= set("-: ") for c in row):
                rows.append(row)
            i += 1
        if rows:
            cols = len(rows[0])
            table = doc.add_table(rows=len(rows), cols=cols)
            table.style = "Table Grid"
            for r, row_data in enumerate(rows):
                for c in range(cols):
                    table.cell(r, c).text = row_data[c] if c < len(row_data) else ""
    else:
        doc.add_paragraph(line)
        i += 1

doc.save("Pasport_proekta_Mamaev.docx")
print("OK: Pasport_proekta_Mamaev.docx")
