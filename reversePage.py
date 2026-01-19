# This script reverse the pdf pages count upside down
# First page become the last page, and last page become the first page

from pypdf import PdfReader, PdfWriter

reader = PdfReader("(3 padded) NOTA HIZIB ISTIGHFAR YASIN FADHILAH_260119_123003.pdf")
writer = PdfWriter()

# Reverse the pages
for page in reversed(reader.pages):
    writer.add_page(page)

# Save the inverted PDF
with open("(4 reversed page order because it's arabic) NOTA HIZIB ISTIGHFAR YASIN FADHILAH_260119_123003.pdf", "wb") as f:
    writer.write(f)

print("PDF pages inverted successfully!")