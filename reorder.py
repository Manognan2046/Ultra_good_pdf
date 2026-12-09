from pypdf import PdfReader, PdfWriter

reader = PdfReader("Kridaz_Summer_Evaluation_Updated_Individual_Contributions.pdf")
writer = PdfWriter()

order = list(range(0, 21)) + [24] + list(range(21, 24)) + list(range(25, 38))
for idx in order:
    writer.add_page(reader.pages[idx])

with open("Kridaz_Reordered.pdf", "wb") as f:
    writer.write(f)