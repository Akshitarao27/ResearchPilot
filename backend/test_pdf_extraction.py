from pypdf import PdfReader

file_path = input("Enter the path of your PDF: ").strip()

reader = PdfReader(file_path)

print("\n========== PDF EXTRACTION TEST ==========\n")
print("Total pages:", len(reader.pages))

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""

    print(f"\n--- PAGE {page_number} ---\n")
    print(text)
    print("\n" + "=" * 50)