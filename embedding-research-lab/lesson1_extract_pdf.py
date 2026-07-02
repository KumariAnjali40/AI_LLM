import fitz

pdf_path = "data/test_document.pdf"

doc = fitz.open(pdf_path)

print("=" * 60)
print("PDF INFORMATION")
print("=" * 60)

print(f"Total Pages : {len(doc)}")

full_text = ""

for page_number, page in enumerate(doc):

    text = page.get_text()

    print(f"Page {page_number + 1} : {len(text)} characters")

    full_text += text

print("=" * 60)

print("Total Characters :", len(full_text))

print("Total Words :", len(full_text.split()))

with open("output_extracted.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print("\nText saved successfully.")