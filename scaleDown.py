# Scale down the PDF to "true" US Letter size
# Use it with the PDF that have the aspect ratio of US Letter size, but it's larger/smaller

import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

# crude argument handling
if(len(sys.argv) != 2):
    print(sys.argv[0]+" requires 1 argument!\nexiting..")
    exit(1)
pdf_filename: str = sys.argv[1]
if(not pdf_filename.lower().endswith(".pdf")):
    print("Make sure your PDF file extension is .pdf!\nexiting..")
    exit(1)

# Input and output PDF
input_pdf: str = pdf_filename
output_pdf: str = "squished.pdf" # I'll fix this later

# US Letter in pt (1 inch = 72 pt)
US_LETTER_WIDTH = 8.5 * 72
US_LETTER_HEIGHT = 11 * 72

reader = PdfReader(input_pdf)
writer = PdfWriter()

for page in reader.pages:
    orig_width = float(page.mediabox.width)
    orig_height = float(page.mediabox.height)
    
    # Scaling factors for width and height separately
    scale_x = US_LETTER_WIDTH / orig_width
    scale_y = US_LETTER_HEIGHT / orig_height
    
    # Scale contents (squish/stretch if needed)
    page.scale_by(1)  # reset any previous scaling
    page.add_transformation([scale_x, 0, 0, scale_y, 0, 0])
    
    # Force media box to US Letter
    page.mediabox = RectangleObject([0, 0, US_LETTER_WIDTH, US_LETTER_HEIGHT])
    
    writer.add_page(page)

with open(output_pdf, "wb") as f:
    writer.write(f)

print(f"Squished PDF saved as {output_pdf}")
