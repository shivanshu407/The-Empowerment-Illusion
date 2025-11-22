from markdown_pdf import MarkdownPdf, Section
import os
import re

# Convert VIBE3_ACADEMIC_REPORT.md
print("=" * 70)
print("CONVERTING VIBE 3.0 ACADEMIC REPORT TO PDF")
print("=" * 70)

md_file = "VIBE3_ACADEMIC_REPORT.md"
pdf_file = "VIBE3_ACADEMIC_REPORT.pdf"

print(f"Input: {md_file}")
print(f"Output: {pdf_file}")

with open(md_file, 'r', encoding='utf-8') as f:
    md_content = f.read()

# Fix image paths
project_dir = os.getcwd().replace('\\', '/')
md_content = md_content.replace('/c:/Users/SHIVANSHU/Desktop/VIBE Project/data/', f'{project_dir}/data/')

# Remove internal links
md_content = re.sub(r'\[(.*?)\]\(#.*?\)', r'\1', md_content)

# Create PDF
pdf = MarkdownPdf(toc_level=2)
pdf.add_section(Section(md_content, toc=False))
pdf.meta["title"] = "The Empowerment Illusion Audit - VIBE 3.0"
pdf.meta["author"] = "VIBE Research Team"

try:
    pdf.save(pdf_file)
    print(f"\n✅ VIBE 3.0 PDF created successfully!")
    print(f"📄 Location: {os.path.abspath(pdf_file)}")
    print(f"📊 File size: {os.path.getsize(pdf_file) / 1024:.1f} KB")
except Exception as e:
    print(f"❌ Error creating PDF: {e}")

print("\n" + "=" * 70)
print("CONVERTING VIBE 2.0 ITEM SONG REPORT TO PDF")
print("=" * 70)

md_file2 = "VIBE2_ITEM_SONG_REPORT.md"
pdf_file2 = "VIBE2_ITEM_SONG_REPORT.pdf"

print(f"Input: {md_file2}")
print(f"Output: {pdf_file2}")

with open(md_file2, 'r', encoding='utf-8') as f:
    md_content2 = f.read()

# Fix image paths
md_content2 = md_content2.replace('/c:/Users/SHIVANSHU/Desktop/VIBE Project/data/', f'{project_dir}/data/')

# Remove internal links
md_content2 = re.sub(r'\[(.*?)\]\(#.*?\)', r'\1', md_content2)

# Create PDF
pdf2 = MarkdownPdf(toc_level=2)
pdf2.add_section(Section(md_content2, toc=False))
pdf2.meta["title"] = "The Male Gaze in Music - VIBE 2.0"
pdf2.meta["author"] = "VIBE Research Team"

try:
    pdf2.save(pdf_file2)
    print(f"\n✅ VIBE 2.0 PDF created successfully!")
    print(f"📄 Location: {os.path.abspath(pdf_file2)}")
    print(f"📊 File size: {os.path.getsize(pdf_file2) / 1024:.1f} KB")
except Exception as e:
    print(f"❌ Error creating PDF: {e}")

print("\n" + "=" * 70)
print("PDF GENERATION COMPLETE")
print("=" * 70)
