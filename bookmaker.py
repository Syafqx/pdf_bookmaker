import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

# A4 lanscape size in points (1 in = 72 pt)
A4_HEIGHT: float = 210 / 25.4 * 72
A4_WIDTH: float = 297 / 25.4 * 72

# crude argument handling
if(len(sys.argv) != 2):
    print(sys.argv[0]+" requires 1 argument!\nexiting..")
    exit(1)
pdf_filename: str = sys.argv[1]
if(not pdf_filename.lower().endswith(".pdf")):
    print("Make sure your PDF file extension is .pdf!\nexiting..")
    exit(1)


reader: PdfReader = PdfReader(pdf_filename)
writer: PdfWriter = PdfWriter()

pages = reader.pages

i = 0
while i < len(pages):
    # Create a blank A4 landscape page
    new_page = writer.add_blank_page(width=A4_WIDTH, height=A4_HEIGHT)
    
    for j in range(2):
        if i >= len(pages):
            break
        
        page = pages[i]
        i += 1
        
        # Optional: rotate 90° clockwise
        page.rotate(90)
        
        # Original dimensions after rotation
        orig_width = float(page.mediabox.width)
        orig_height = float(page.mediabox.height)
        
        # Target dimensions for half the landscape page
        target_width = A4_WIDTH / 2
        target_height = A4_HEIGHT
        
        # Scale factor to maintain aspect ratio
        scale = min(target_width / orig_width, target_height / orig_height)
        new_width = orig_width * scale
        new_height = orig_height * scale
        
        # X offset: first page left, second page right
        x_offset = 0 if j == 0 else A4_WIDTH / 2 + (target_width - new_width)/2
        # Y offset: center vertically
        y_offset = (A4_HEIGHT - new_height) / 2
        
        # Apply scaling and translation
        page.add_transformation([scale, 0, 0, scale, x_offset, y_offset])
        new_page.merge_page(page)

# Save output PDF
with open("2up_a4_landscape.pdf", "wb") as f:
    writer.write(f)

print("2-up A4 landscape PDF saved as 2up_a4_landscape.pdf")