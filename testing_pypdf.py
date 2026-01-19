from pypdf import PdfReader, PdfWriter, Transformation

# A4 lanscape size in points (1 in = 72 pt)
# A4_HEIGHT: float = (210 / 25.4) * 72
# A4_WIDTH: float = (297 / 25.4) * 72

A4_WIDTH : int = 842
A4_HEIGHT: int = 595

SCALING_FACTOR: float = 0.68790849673
offY = (A4_HEIGHT-(792*SCALING_FACTOR))/2

reader: PdfReader = PdfReader("(4 reversed page order because it's arabic) NOTA HIZIB ISTIGHFAR YASIN FADHILAH_260119_123003.pdf")
writer: PdfWriter = PdfWriter()
pages = reader.pages


SIG_PAGES = 64
sheet_count = SIG_PAGES // 2
for k in range(sheet_count):
    is_even_page = k%2

    new_page = writer.add_blank_page(width=A4_WIDTH, height=A4_HEIGHT)

    if is_even_page == 0:
        left_index  = SIG_PAGES - 1 - k
        right_index = k
    else:
        left_index  = k
        right_index = SIG_PAGES - 1 - k

    # left side
    new_page.merge_transformed_page(
        pages[left_index],
        Transformation()
            .scale(SCALING_FACTOR, SCALING_FACTOR)
            .translate(0, offY)
    )

    # right side
    new_page.merge_transformed_page(
        pages[right_index],
        Transformation()
            .scale(SCALING_FACTOR, SCALING_FACTOR)
            .translate(A4_WIDTH / 2, offY)
    )

    print(f"{left_index+1:02d} {right_index+1:02d}")


with open("final.pdf", "wb") as f:
    writer.write(f)

print(A4_WIDTH)
print(A4_HEIGHT)