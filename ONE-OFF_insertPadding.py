# THIS SCRIPT IS A ONE-OFF SCRIPT

from pypdf import PdfReader, PdfWriter

reader = PdfReader("(2 watermark_removed) NOTA HIZIB ISTIGHFAR YASIN FADHILAH_260119_123003.pdf")
writer = PdfWriter()

# Reference size from page 1
ref_page = reader.pages[0]
width = ref_page.mediabox.width
height = ref_page.mediabox.height

# Page 1
writer.add_page(reader.pages[0])

# Insert blank page AFTER page 1
writer.add_blank_page(width=width, height=height)

# Page 2
writer.add_page(reader.pages[1])

# Add remaining pages
for page in reader.pages[2:]:
    writer.add_page(page)

# Insert blank page at the end
writer.add_blank_page(width=width, height=height)

with open("(3 padded) NOTA HIZIB ISTIGHFAR YASIN FADHILAH_260119_123003.pdf", "wb") as f:
    writer.write(f)