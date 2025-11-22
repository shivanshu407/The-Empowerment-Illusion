from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER

def create_focused_methodology():
    """Create a focused methodology section for the VIBE project report"""
    
    doc = SimpleDocTemplate("VIBE_METHODOLOGY_SECTION.pdf", pagesize=A4,
                          rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=72)
    
    styles = getSampleStyleSheet()
    
    # Custom styles based on the reference format
    section_title = ParagraphStyle(
        'SectionTitle',
        parent=styles['Heading1'],
        fontSize=14,
        spaceAfter=18,
        spaceBefore=12,
        alignment=TA_CENTER,
        textColor=colors.black,
        fontName='Helvetica-Bold'
    )
    
    subsection_title = ParagraphStyle(
        'SubsectionTitle',
        parent=styles['Heading2'],
        fontSize=12,
        spaceAfter=10,
        spaceBefore=8,
        textColor=colors.black,
        fontName='Helvetica-Bold'
    )
    
    subsubsection_title = ParagraphStyle(
        'SubSubsectionTitle',
        parent=styles['Heading3'],
        fontSize=11,
        spaceAfter=6,
        spaceBefore=6,
        textColor=colors.black,
        fontName='Helvetica-Bold'
    )
    
    body_text = ParagraphStyle(
        'BodyText',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6,
        alignment=TA_JUSTIFY,
        fontName='Helvetica'
    )
    
    bullet_text = ParagraphStyle(
        'BulletText',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=4,
        leftIndent=20,
        fontName='Helvetica'
    )
    
    content = []
    
    # Main Section Title
    content.append(Paragraph("IV. METHODOLOGY", section_title))
    content.append(Spacer(1, 12))
    
    # A. Research Design
    content.append(Paragraph("A. Research Design", subsection_title))
    content.append(Paragraph("This study employs a <b>mixed-methods comparative analysis</b> to investigate the evolution of women's objectification in Bollywood music videos over a 30-year period (1993-2022). The research utilizes both quantitative content analysis and qualitative thematic examination to address the central question: Has women's objectification stopped or been repackaged in contemporary Bollywood music videos?", body_text))
    
    content.append(Paragraph("The study adopts a <b>case study approach</b> comparing two culturally significant music videos: \"Choli Ke Peeche\" (1993) from <i>Khalnayak</i> and \"Besharam Rang\" (2022) from <i>Pathaan</i>. This temporal comparison enables analysis of objectification techniques, audience perception shifts, and cultural discourse evolution.", body_text))
    content.append(Spacer(1, 8))
    
    # B. Case Selection Criteria
    content.append(Paragraph("B. Case Selection Criteria", subsection_title))
    content.append(Paragraph("1. <b>Historical Case - \"Choli Ke Peeche\" (1993)</b>", subsubsection_title))
    content.append(Paragraph("• Documented controversy and public protests", bullet_text))
    content.append(Paragraph("• Media bans and censorship issues", bullet_text))
    content.append(Paragraph("• Representative of explicit 1990s objectification", bullet_text))
    content.append(Paragraph("• Cultural benchmark for objectification discourse", bullet_text))
    
    content.append(Paragraph("2. <b>Contemporary Case - \"Besharam Rang\" (2022)</b>", subsubsection_title))
    content.append(Paragraph("• High-budget production with major star cast", bullet_text))
    content.append(Paragraph("• Generated contemporary cultural discussions", bullet_text))
    content.append(Paragraph("• Representative of modern Bollywood aesthetics", bullet_text))
    content.append(Paragraph("• Significant online engagement and viewership", bullet_text))
    content.append(Spacer(1, 8))
    
    # C. Data Collection Methods
    content.append(Paragraph("C. Data Collection Methods", subsection_title))
    
    content.append(Paragraph("1. <b>Visual Content Analysis</b>", subsubsection_title))
    content.append(Paragraph("Frame extraction was conducted using <b>FFmpeg 8.0</b> with systematic sampling at regular intervals. Eight representative frames per video were extracted in high-resolution PNG format (1920x1080) for detailed visual analysis using a 7-point Male Gaze Coding Framework based on Laura Mulvey's theoretical foundation.", body_text))
    
    content.append(Paragraph("2. <b>Audience Response Data Collection</b>", subsubsection_title))
    
    # Data collection table
    data_collection_data = [
        ["Parameter", "Choli Ke Peeche (1993)", "Besharam Rang (2022)"],
        ["Data Source", "YouTube video comments", "YouTube official video"],
        ["Collection Tool", "yt-dlp extraction", "Web scraping, Selenium"],
        ["Sample Size", "1,495 comments", "13,709 comments"],
        ["Time Period", "2024-2025 (retrospective)", "2022-2024 (contemporary)"],
        ["Data Format", "Text, metadata, timestamps", "Text, engagement metrics"]
    ]
    
    data_table = Table(data_collection_data, colWidths=[1.5*inch, 1.75*inch, 1.75*inch])
    data_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    content.append(data_table)
    content.append(Spacer(1, 12))
    
    # D. Analytical Framework
    content.append(Paragraph("D. Analytical Framework", subsection_title))
    
    content.append(Paragraph("1. <b>Quantitative Analysis</b>", subsubsection_title))
    content.append(Paragraph("• <b>Sentiment Analysis:</b> Automated classification using Python libraries", bullet_text))
    content.append(Paragraph("• <b>Statistical Comparison:</b> Percentage calculations and ratio analysis", bullet_text))
    content.append(Paragraph("• <b>Engagement Metrics:</b> Volume analysis and interaction patterns", bullet_text))
    content.append(Paragraph("• <b>Temporal Patterns:</b> Comment distribution over time", bullet_text))
    
    content.append(Paragraph("2. <b>Qualitative Analysis</b>", subsubsection_title))
    content.append(Paragraph("• <b>Thematic Coding:</b> Inductive analysis of comment content", bullet_text))
    content.append(Paragraph("• <b>Critical Discourse Analysis:</b> Examination of objectification awareness", bullet_text))
    content.append(Paragraph("• <b>Visual Content Analysis:</b> Male Gaze framework application", bullet_text))
    content.append(Paragraph("• <b>Comparative Analysis:</b> Cross-temporal pattern identification", bullet_text))
    content.append(Spacer(1, 8))
    
    # E. Technical Implementation
    content.append(Paragraph("E. Technical Implementation", subsection_title))
    
    # Technical tools table
    tech_data = [
        ["Component", "Tool/Technology", "Purpose"],
        ["Video Processing", "FFmpeg 8.0", "Frame extraction and analysis"],
        ["Data Collection", "yt-dlp, Python 3.12", "Comment extraction and processing"],
        ["Data Analysis", "Pandas, NumPy", "Statistical analysis and manipulation"],
        ["Text Processing", "NLTK, TextBlob", "Sentiment analysis and NLP"],
        ["Visualization", "Matplotlib, Plotly", "Data visualization and reporting"],
        ["Web Automation", "Selenium WebDriver", "Backup data collection method"]
    ]
    
    tech_table = Table(tech_data, colWidths=[1.5*inch, 1.5*inch, 2*inch])
    tech_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    content.append(tech_table)
    content.append(Spacer(1, 12))
    
    # F. Validation and Reliability
    content.append(Paragraph("F. Validation and Reliability", subsection_title))
    content.append(Paragraph("Data reliability was ensured through multiple validation mechanisms:", body_text))
    content.append(Paragraph("• <b>Cross-verification:</b> Multiple extraction attempts to ensure data completeness", bullet_text))
    content.append(Paragraph("• <b>Sample representativeness:</b> Analysis of comment distribution patterns", bullet_text))
    content.append(Paragraph("• <b>Temporal consistency:</b> Verification of comment authenticity and timing", bullet_text))
    content.append(Paragraph("• <b>Technical validation:</b> Comparison of automated vs. manual sentiment analysis on sample data", bullet_text))
    content.append(Spacer(1, 8))
    
    # G. Ethical Considerations
    content.append(Paragraph("G. Ethical Considerations", subsection_title))
    content.append(Paragraph("The study adheres to ethical research standards for digital content analysis:", body_text))
    content.append(Paragraph("• Analysis of publicly available content only", bullet_text))
    content.append(Paragraph("• No personal identification or privacy violation", bullet_text))
    content.append(Paragraph("• Aggregated data presentation to protect individual anonymity", bullet_text))
    content.append(Paragraph("• Compliance with platform terms of service", bullet_text))
    content.append(Spacer(1, 8))
    
    # H. Limitations
    content.append(Paragraph("H. Study Limitations", subsection_title))
    content.append(Paragraph("Several limitations were acknowledged in this study:", body_text))
    content.append(Paragraph("• <b>Temporal bias:</b> 1993 comments reflect retrospective modern viewership rather than contemporary audience", bullet_text))
    content.append(Paragraph("• <b>Platform limitation:</b> Analysis restricted to YouTube audience demographics", bullet_text))
    content.append(Paragraph("• <b>Language constraints:</b> Focus on English and Roman script Hindi comments", bullet_text))
    content.append(Paragraph("• <b>Sample scope:</b> Limited to two case studies within Bollywood context", bullet_text))
    content.append(Spacer(1, 8))
    
    # I. Data Processing Pipeline
    content.append(Paragraph("I. Data Processing Pipeline", subsection_title))
    content.append(Paragraph("The data processing followed a systematic pipeline:", body_text))
    content.append(Paragraph("1. <b>Data Extraction:</b> Automated collection using yt-dlp with metadata preservation", bullet_text))
    content.append(Paragraph("2. <b>Data Cleaning:</b> Removal of duplicate comments, spam filtering, and format standardization", bullet_text))
    content.append(Paragraph("3. <b>Sentiment Classification:</b> Application of sentiment analysis algorithms with manual validation", bullet_text))
    content.append(Paragraph("4. <b>Thematic Coding:</b> Identification of objectification awareness indicators through keyword analysis", bullet_text))
    content.append(Paragraph("5. <b>Statistical Analysis:</b> Comparative metrics calculation and significance testing", bullet_text))
    content.append(Paragraph("6. <b>Visualization:</b> Creation of comparative charts and summary tables for result presentation", bullet_text))
    
    content.append(Spacer(1, 16))
    
    # Summary paragraph
    content.append(Paragraph("This methodology provides a robust framework for investigating objectification evolution in Bollywood music videos through systematic comparison of visual content and audience responses across a 30-year timespan. The mixed-methods approach enables both quantitative measurement of change and qualitative understanding of cultural discourse shifts.", body_text))
    
    # Build PDF
    doc.build(content)
    
    print("✅ FOCUSED METHODOLOGY SECTION CREATED!")
    print("📄 File: VIBE_METHODOLOGY_SECTION.pdf")
    print("📖 Academic format methodology section ready for report inclusion")
    print("🎯 Structured following reference report format")

if __name__ == "__main__":
    create_focused_methodology()