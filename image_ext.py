from pathlib import Path

from pypdf import PdfReader
import pytesseract

path = Path("sample pdf/DS Lab File.pdf.pdf (1).pdf")
output_folder = Path("Output")
output_folder.mkdir(parents=True, exist_ok=True)

reader = PdfReader(path)
print(f"Number of pages: {len(reader.pages)}")
print(f"Extracting images to: {output_folder.resolve()}")

with open("images.txt", "w", encoding="utf-8") as file:
    for page in reader.pages:
        for image in page.images:
            text = pytesseract.image_to_string(image.image)
            print(text)
            file.write(text + "\n")

print("Done. Extracted text saved in images.txt")
