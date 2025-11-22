"""generate_presentation_pdfs.py
Convert markdown files to formatted PDFs for presentation.
"""
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors
import re
from pathlib import Path

def parse_markdown_to_elements(md_text, styles):
    """Convert markdown text to reportlab flowables."""
    elements = []
    lines = md_text.split('\n')
    
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        
        # Skip empty lines
        if not line:
            elements.append(Spacer(1, 0.1*inch))
            i += 1
            continue
        
        # H1 headers (# )
        if line.startswith('# '):
            text = line[2:].strip()
            elements.append(Spacer(1, 0.2*inch))
            elements.append(Paragraph(text, styles['CustomH1']))
            elements.append(Spacer(1, 0.15*inch))
            i += 1
            continue
        
        # H2 headers (## )
        if line.startswith('## '):
            text = line[3:].strip()
            elements.append(Spacer(1, 0.15*inch))
            elements.append(Paragraph(text, styles['CustomH2']))
            elements.append(Spacer(1, 0.1*inch))
            i += 1
            continue
        
        # H3 headers (### )
        if line.startswith('### '):
            text = line[4:].strip()
            elements.append(Spacer(1, 0.1*inch))
            elements.append(Paragraph(text, styles['CustomH3']))
            elements.append(Spacer(1, 0.08*inch))
            i += 1
            continue
        
        # Bullet lists (- )
        if line.startswith('- '):
            bullet_items = []
            while i < len(lines) and lines[i].startswith('- '):
                bullet_items.append(lines[i][2:].strip())
                i += 1
            for item in bullet_items:
                elements.append(Paragraph(f"• {item}", styles['CustomBody']))
                elements.append(Spacer(1, 0.05*inch))
            continue
        
        # Code blocks (```)
        if line.startswith('```'):
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].startswith('```'):
                code_lines.append(lines[i])
                i += 1
            if code_lines:
                code_text = '\n'.join(code_lines)
                elements.append(Paragraph(f'<font name="Courier" size="8">{code_text}</font>', styles['CustomCode']))
                elements.append(Spacer(1, 0.1*inch))
            i += 1
            continue
        
        # Tables (| ... |)
        if '|' in line and i + 1 < len(lines) and '|' in lines[i + 1]:
            table_lines = []
            while i < len(lines) and '|' in lines[i]:
                table_lines.append(lines[i])
                i += 1
            
            if len(table_lines) >= 2:
                # Parse table
                rows = []
                for tl in table_lines:
                    cells = [c.strip() for c in tl.split('|')[1:-1]]
                    if cells and not all(c.startswith('-') for c in cells):
                        rows.append(cells)
                
                if rows:
                    table = Table(rows, hAlign='LEFT')
                    table.setStyle(TableStyle([
                        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                        ('FONTSIZE', (0, 0), (-1, 0), 10),
                        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                        ('GRID', (0, 0), (-1, -1), 1, colors.black),
                        ('FONTSIZE', (0, 1), (-1, -1), 8),
                    ]))
                    elements.append(table)
                    elements.append(Spacer(1, 0.15*inch))
            continue
        
        # Horizontal rules (---)
        if line.startswith('---'):
            elements.append(Spacer(1, 0.1*inch))
            elements.append(Paragraph('<hr/>', styles['CustomBody']))
            elements.append(Spacer(1, 0.1*inch))
            i += 1
            continue
        
        # Blockquote (> )
        if line.startswith('> '):
            text = line[2:].strip()
            elements.append(Paragraph(f'<i>{text}</i>', styles['CustomItalic']))
            elements.append(Spacer(1, 0.08*inch))
            i += 1
            continue
        
        # Bold/italic inline formatting
        text = line
        text = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', text)
        text = re.sub(r'\*(.+?)\*', r'<i>\1</i>', text)
        text = re.sub(r'`(.+?)`', r'<font name="Courier">\1</font>', text)
        
        # Regular paragraph
        elements.append(Paragraph(text, styles['CustomBody']))
        elements.append(Spacer(1, 0.08*inch))
        i += 1
    
    return elements


def create_pdf(md_file, output_pdf, title):
    """Generate PDF from markdown file."""
    # Read markdown
    md_text = Path(md_file).read_text(encoding='utf-8')
    
    # Create PDF
    doc = SimpleDocTemplate(
        str(output_pdf),
        pagesize=letter,
        rightMargin=0.75*inch,
        leftMargin=0.75*inch,
        topMargin=0.75*inch,
        bottomMargin=0.75*inch
    )
    
    # Define styles
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name='CustomH1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#1a1a1a'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='CustomH2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#2c2c2c'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='CustomH3',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=colors.HexColor('#3c3c3c'),
        spaceAfter=8,
        spaceBefore=8,
        fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        name='CustomBody',
        parent=styles['BodyText'],
        fontSize=10,
        leading=14,
        alignment=TA_JUSTIFY
    ))
    styles.add(ParagraphStyle(
        name='CustomCode',
        parent=styles['Code'],
        fontSize=8,
        fontName='Courier',
        leftIndent=20,
        rightIndent=20,
        backgroundColor=colors.lightgrey
    ))
    styles.add(ParagraphStyle(
        name='CustomItalic',
        parent=styles['Italic'],
        fontSize=10,
        leftIndent=20
    ))
    
    # Build content
    story = []
    
    # Title page
    story.append(Spacer(1, 2*inch))
    story.append(Paragraph(f'<b>{title}</b>', ParagraphStyle(
        name='Title',
        fontSize=24,
        alignment=TA_CENTER,
        textColor=colors.HexColor('#1a1a1a'),
        fontName='Helvetica-Bold'
    )))
    story.append(Spacer(1, 0.5*inch))
    story.append(Paragraph(
        'VIBE Project: Visual & Reception Analysis',
        ParagraphStyle(name='Subtitle', fontSize=14, alignment=TA_CENTER)
    ))
    story.append(Spacer(1, 0.3*inch))
    story.append(Paragraph(
        '"Besharam Rang" from Pathaan',
        ParagraphStyle(name='Subtitle2', fontSize=12, alignment=TA_CENTER, textColor=colors.grey)
    ))
    story.append(PageBreak())
    
    # Content
    elements = parse_markdown_to_elements(md_text, styles)
    story.extend(elements)
    
    # Build PDF
    doc.build(story)
    print(f"✓ PDF generated: {output_pdf}")


def main():
    # Generate Presentation PDF
    create_pdf(
        'PRESENTATION_METHOD_SHORT.md',
        'Presentation_Methodology.pdf',
        'Project Methodology & Findings'
    )
    
    # Generate Internal Glossary PDF
    create_pdf(
        'INTERNAL_FULL_METHOD_GLOSSARY.md',
        'Internal_Full_Method_Glossary.pdf',
        'Complete Methodology Guide & Glossary'
    )
    
    print("\n✓ Both PDFs successfully generated!")
    print("  → Presentation_Methodology.pdf")
    print("  → Internal_Full_Method_Glossary.pdf")


if __name__ == '__main__':
    main()
