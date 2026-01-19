from pypdf import PdfReader, PdfWriter

from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject

def remove_background_images_from_pdf(input_pdf_path, output_pdf_path):
    reader = PdfReader(input_pdf_path)
    writer = PdfWriter()

    for page_number, page in enumerate(reader.pages):
        resources = page.get("/Resources")
        if not resources:
            writer.add_page(page)
            continue

        xobjects = resources.get("/XObject")
        if not xobjects:
            writer.add_page(page)
            continue

        # Find the largest image (assumed background)
        largest_image_name = None
        largest_area = 0

        for name, obj in xobjects.items():
            obj = obj.get_object()
            if obj.get("/Subtype") == "/Image":
                width = obj.get("/Width", 0)
                height = obj.get("/Height", 0)
                area = width * height

                if area > largest_area:
                    largest_area = area
                    largest_image_name = name

        # Remove only the background image
        if largest_image_name:
            del xobjects[largest_image_name]
            print(f"Removed background image {largest_image_name} from page {page_number}")

        writer.add_page(page)

    with open(output_pdf_path, "wb") as f:
        writer.write(f)

    print(f"Background images removed. Saved to {output_pdf_path}")

# Example usage:
# remove_background_images_from_pdf("input.pdf", "output_no_images.pdf")

remove_background_images_from_pdf("NOTA HIZIB ISTIGHFAR YASIN FADHILAH_260119_123003.pdf","WATERMARK_REMOVED_NOTA HIZIB ISTIGHFAR YASIN FADHILAH_260119_123003.pdf")