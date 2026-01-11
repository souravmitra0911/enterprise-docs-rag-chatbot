from docx import Document

def save_to_docx(text, filename="AI_Response.docx"):
    doc = Document()
    doc.add_heading("AI Generated Content", level=1)

    for line in text.split("\n"):
        doc.add_paragraph(line)

    doc.save(filename)
    return filename
