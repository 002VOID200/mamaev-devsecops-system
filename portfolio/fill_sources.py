from docx import Document

doc = Document("Pasport_proekta_Mamaev.docx")

SOURCES = [
    "1. Docker Docs. Docker Compose. — URL: https://docs.docker.com/compose/ (дата обращения: 17.12.2026).",
    "2. nginx documentation. Module ngx_http_limit_req_module. — URL: https://nginx.org/en/docs/http/ngx_http_limit_req_module.html (дата обращения: 17.12.2026).",
    "3. OWASP Top 10:2021. — URL: https://owasp.org/Top10/ (дата обращения: 17.12.2026).",
    "4. Spring Boot Reference Documentation. — URL: https://docs.spring.io/spring-boot/ (дата обращения: 17.12.2026).",
    "5. PostgreSQL Documentation. — URL: https://www.postgresql.org/docs/16/ (дата обращения: 17.12.2026).",
    "6. Redis Documentation. — URL: https://redis.io/docs/ (дата обращения: 17.12.2026).",
]

# Найти заголовок "Список использованных источников" и вставить источники после него
inserted = False
for i, p in enumerate(doc.paragraphs):
    if p.text.strip() == "Список использованных источников":
        # вставляем в обратном порядке, чтобы сохранить порядок
        anchor = p._element
        for s in reversed(SOURCES):
            new_p = doc.add_paragraph(s)
            anchor.addnext(new_p._element)
        inserted = True
        break

if not inserted:
    doc.add_paragraph("Список использованных источников")
    for s in SOURCES:
        doc.add_paragraph(s)

doc.save("Pasport_proekta_Mamaev.docx")
print("OK: источники добавлены")
