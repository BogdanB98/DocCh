from docx import Document
from tkinter import Tk, filedialog
import language_tool_python

tool = language_tool_python.LanguageTool('ro')  # limba română
text = "Acesta este un test. Avem greseli de scris"
matches = tool.check(text)

for match in matches:
    print(match.ruleId, match.message, match.replacements)

# Lista cu capitole obligatorii
capitole_obligatorii = ["Introducere", "SSM", "Împământare", "Canalizație", "Concluzii"]

def selecteaza_document():
    root = Tk()
    root.withdraw()  # ascunde fereastra principală
    path_docx = filedialog.askopenfilename(
        title="Selectează documentul",
        filetypes=[("Documente Word", "*.docx")]
    )
    return path_docx

def verifica_document(path_docx):
    doc = Document(path_docx)
    text_complet = "\n".join([par.text for par in doc.paragraphs])

    lipsesc = []
    for cap in capitole_obligatorii:
        if cap.lower() not in text_complet.lower():
            lipsesc.append(cap)

    if lipsesc:
        print("Capitole lipsă:", ", ".join(lipsesc))
    else:
        print("Documentul conține toate capitolele obligatorii!")

if __name__ == "__main__":
    fisier = selecteaza_document()
    if fisier:
        verifica_document(fisier)
    else:
        print("Nu ai selectat niciun document.")
