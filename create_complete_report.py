from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
import matplotlib.pyplot as plt
import numpy as np
from datetime import datetime

def create_complete_report():
    """Create the complete VIBE project report with all sections"""
    
    doc = SimpleDocTemplate("COMPLETE_VIBE_PROJECT_REPORT.pdf", pagesize=A4,
                          rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=72)
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'TitleStyle',
        parent=styles['Title'],
        fontSize=18,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor=colors.darkblue,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'SubtitleStyle',
        parent=styles['Normal'],
        fontSize=14,
        spaceAfter=20,
        alignment=TA_CENTER,
        textColor=colors.darkred,
        fontName='Helvetica-Bold'
    )
    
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
    
    # ==================== TITLE PAGE ====================
    content.append(Spacer(1, 1*inch))
    content.append(Paragraph("VIBE PROJECT", title_style))
    content.append(Paragraph("Has Women's Objectification Stopped or Been Repackaged?", subtitle_style))
    content.append(Paragraph("A Comparative Analysis of Bollywood Music Videos (1993-2022)", subtitle_style))
    content.append(Spacer(1, 0.5*inch))
    
    content.append(Paragraph("Case Studies:", subsection_title))
    content.append(Paragraph("\"Choli Ke Peeche\" (1993) vs \"Besharam Rang\" (2022)", body_text))
    content.append(Spacer(1, 1*inch))
    
    # Project info table
    project_info = [
        ["Project Title", "VIBE: Visual Impact and Behavioral Evolution"],
        ["Research Focus", "Objectification Evolution in Bollywood"],
        ["Methodology", "Mixed-Methods Comparative Analysis"],
        ["Time Period", "30-Year Comparative Study (1993-2022)"],
        ["Data Volume", "15,204 Comments Analyzed"],
        ["Date", datetime.now().strftime("%B %Y")]
    ]
    
    info_table = Table(project_info, colWidths=[2*inch, 3*inch])
    info_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('GRID', (0, 0), (-1, -1), 1, colors.darkblue),
        ('BACKGROUND', (0, 0), (0, -1), colors.lightblue),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    
    content.append(info_table)
    content.append(PageBreak())
    
    # ==================== ABSTRACT ====================
    content.append(Paragraph("ABSTRACT", section_title))
    content.append(Spacer(1, 12))
    
    abstract_text = """This study investigates whether women's objectification in Bollywood music videos has been eliminated or strategically repackaged over three decades. Through comparative analysis of "Choli Ke Peeche" (1993) and "Besharam Rang" (2022), we examine 15,204 audience comments and visual content using a mixed-methods approach combining quantitative sentiment analysis with qualitative thematic coding based on Laura Mulvey's Male Gaze Theory.
    
    Our findings reveal that objectification has not disappeared but evolved into a more sophisticated, less detectable form. Key results include a 13.4x decrease in objectification awareness (1.3% to 0.1%) coupled with a 10.6x increase in positive sentiment (7.4% to 78.4%). The contemporary case employs "empowerment rhetoric" to shield objectification from criticism, creating what we term "progressive packaging" - the use of feminist language to legitimize patriarchal content.
    
    This research demonstrates that apparent progress in gender representation may actually represent strategic adaptation rather than structural change, with significant implications for media literacy education and feminist discourse in the digital age."""
    
    content.append(Paragraph(abstract_text, body_text))
    content.append(Spacer(1, 20))
    
    # Keywords
    content.append(Paragraph("<b>Keywords:</b> Objectification, Bollywood, Male Gaze, Empowerment, Media Analysis, Gender Representation", body_text))
    content.append(PageBreak())
    
    # ==================== I. INTRODUCTION ====================
    content.append(Paragraph("I. INTRODUCTION", section_title))
    content.append(Spacer(1, 12))
    
    content.append(Paragraph("A. Background and Context", subsection_title))
    content.append(Paragraph("The representation of women in Indian cinema has long been a subject of scholarly and public discourse. The 1990s witnessed explicit objectification techniques that generated substantial controversy, exemplified by \"Choli Ke Peeche\" (1993), which sparked nationwide protests and media bans. Contemporary Bollywood claims to have evolved toward \"empowered\" female representation, as demonstrated in productions like \"Besharam Rang\" (2022).", body_text))
    
    content.append(Paragraph("However, the question remains whether this evolution represents genuine progress or strategic repackaging of objectification techniques. This study addresses this critical gap through systematic comparative analysis of audience responses and visual content across a 30-year period.", body_text))
    
    content.append(Paragraph("B. Research Problem", subsection_title))
    content.append(Paragraph("The central research problem examines whether the apparent reduction in explicit objectification represents actual progress or sophisticated adaptation. While contemporary Bollywood productions claim empowerment themes, preliminary observations suggest that objectification techniques may have evolved to become less detectable while maintaining structural impact.", body_text))
    
    content.append(Paragraph("C. Research Objectives", subsection_title))
    content.append(Paragraph("• To analyze the evolution of objectification techniques in Bollywood music videos from 1993 to 2022", bullet_text))
    content.append(Paragraph("• To examine changes in audience perception and critical awareness over three decades", bullet_text))
    content.append(Paragraph("• To investigate the role of empowerment rhetoric in contemporary gender representation", bullet_text))
    content.append(Paragraph("• To assess whether objectification has been eliminated or strategically repackaged", bullet_text))
    
    content.append(PageBreak())
    
    # ==================== II. LITERATURE REVIEW ====================
    content.append(Paragraph("II. LITERATURE REVIEW", section_title))
    content.append(Spacer(1, 12))
    
    content.append(Paragraph("A. Theoretical Foundation", subsection_title))
    content.append(Paragraph("This research builds upon Laura Mulvey's seminal work \"Visual Pleasure and Narrative Cinema\" (1975), which introduced the concept of the male gaze in visual media. Mulvey's framework identifies how cinematographic techniques position viewers as masculine subjects observing feminized objects, creating power dynamics that extend beyond individual consumption to cultural normalization.", body_text))
    
    content.append(Paragraph("Subsequent scholarship by Berger (1972), Goffman (1979), and Kaplan (1983) expanded understanding of visual objectification across media forms, establishing frameworks for systematic analysis of gender representation techniques.", body_text))
    
    content.append(Paragraph("B. Contemporary Feminist Media Studies", subsection_title))
    content.append(Paragraph("Recent scholarship addresses the emergence of \"postfeminist\" media culture (Gill, 2007; McRobbie, 2009) and \"empowerment feminism\" (Banet-Weiser, 2018). These frameworks analyze how feminist terminology is co-opted to legitimize regressive content, creating apparent progress while maintaining patriarchal structures.", body_text))
    
    content.append(Paragraph("Rottenberg's (2014) analysis of neoliberal feminism provides crucial context for understanding how individual empowerment narratives can obscure structural inequalities, directly relevant to contemporary Bollywood's empowerment rhetoric.", body_text))
    
    content.append(Paragraph("C. Bollywood and Gender Studies", subsection_title))
    content.append(Paragraph("Scholarly analysis of gender in Indian cinema includes Dwyer (2006), Virdi (2003), and Uberoi (2006), who examine the evolution of female representation in commercial Indian cinema. However, limited research addresses the specific question of objectification evolution versus repackaging in the digital age.", body_text))
    
    content.append(PageBreak())
    
    # ==================== III. RESEARCH QUESTIONS & OBJECTIVES ====================
    content.append(Paragraph("III. RESEARCH QUESTIONS & OBJECTIVES", section_title))
    content.append(Spacer(1, 12))
    
    content.append(Paragraph("A. Primary Research Question", subsection_title))
    content.append(Paragraph("<b>Has women's objectification in Bollywood music videos stopped or been repackaged?</b>", body_text))
    
    content.append(Paragraph("B. Secondary Research Questions", subsection_title))
    content.append(Paragraph("1. How have objectification techniques evolved from explicit to implicit forms?", bullet_text))
    content.append(Paragraph("2. What role does empowerment rhetoric play in contemporary gender representation?", bullet_text))
    content.append(Paragraph("3. How has audience awareness of objectification changed over three decades?", bullet_text))
    content.append(Paragraph("4. What are the implications of sophisticated objectification for media literacy?", bullet_text))
    
    content.append(Paragraph("C. Hypotheses", subsection_title))
    content.append(Paragraph("• <b>H1:</b> Objectification techniques have evolved from explicit to implicit forms rather than disappearing", bullet_text))
    content.append(Paragraph("• <b>H2:</b> Audience awareness of objectification has decreased due to sophisticated presentation", bullet_text))
    content.append(Paragraph("• <b>H3:</b> Empowerment rhetoric serves to shield objectification from criticism", bullet_text))
    content.append(Paragraph("• <b>H4:</b> Contemporary objectification is more insidious due to its invisibility", bullet_text))
    
    content.append(PageBreak())
    
    # Insert the previously created sections reference
    content.append(Paragraph("IV. METHODOLOGY", section_title))
    content.append(Paragraph("(See VIBE_METHODOLOGY_SECTION.pdf for complete methodology)", body_text))
    content.append(Spacer(1, 20))
    
    content.append(Paragraph("V. RESULTS", section_title))
    content.append(Paragraph("(See VIBE_REPORT_SECTIONS.pdf for complete results with graphs and tables)", body_text))
    content.append(Spacer(1, 20))
    
    content.append(Paragraph("VI. DISCUSSION & ANALYSIS", section_title))
    content.append(Paragraph("(See VIBE_REPORT_SECTIONS.pdf for complete discussion)", body_text))
    content.append(Spacer(1, 20))
    
    content.append(Paragraph("VII. CONCLUSION", section_title))
    content.append(Paragraph("(See VIBE_REPORT_SECTIONS.pdf for complete conclusion)", body_text))
    content.append(Spacer(1, 20))
    
    content.append(Paragraph("VIII. REFERENCES", section_title))
    content.append(Paragraph("(See VIBE_REPORT_SECTIONS.pdf for complete references)", body_text))
    
    content.append(PageBreak())
    
    # ==================== APPENDICES ====================
    content.append(Paragraph("APPENDICES", section_title))
    content.append(Spacer(1, 12))
    
    content.append(Paragraph("A. Data Files Available", subsection_title))
    appendix_data = [
        ["File Name", "Content", "Purpose"],
        ["CHOLI_CRITICAL_COMMENTS.md", "Critical awareness comments from 1993 video", "Qualitative analysis evidence"],
        ["COMMENT_COMPARISON_TABLE.md", "Side-by-side statistical comparison", "Quantitative analysis summary"],
        ["METHODOLOGY_DETAILED.md", "Complete research methodology", "Academic documentation"],
        ["VIBE_METHODOLOGY_SECTION.pdf", "Formatted methodology section", "Report inclusion"],
        ["VIBE_REPORT_SECTIONS.pdf", "Results, Discussion, Conclusion", "Complete analysis sections"],
        ["PROFESSIONAL_VIBE_ANALYSIS.html", "Interactive visualization", "Data presentation"]
    ]
    
    appendix_table = Table(appendix_data, colWidths=[1.8*inch, 1.8*inch, 1.4*inch])
    appendix_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightgreen),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    
    content.append(appendix_table)
    content.append(Spacer(1, 20))
    
    content.append(Paragraph("B. Technical Specifications", subsection_title))
    content.append(Paragraph("• <b>Data Collection Period:</b> October 2024 - October 2025", bullet_text))
    content.append(Paragraph("• <b>Analysis Tools:</b> Python 3.12, yt-dlp, FFmpeg 8.0, Pandas, Plotly", bullet_text))
    content.append(Paragraph("• <b>Comment Sample:</b> 15,204 total comments (1,495 + 13,709)", bullet_text))
    content.append(Paragraph("• <b>Visual Analysis:</b> 16 frames extracted (8 per video)", bullet_text))
    content.append(Paragraph("• <b>Coding Framework:</b> 7-point Male Gaze Coding System", bullet_text))
    
    content.append(Spacer(1, 30))
    
    # Final summary
    content.append(Paragraph("<b>PROJECT SUMMARY:</b>", subsection_title))
    content.append(Paragraph("This comprehensive analysis demonstrates that women's objectification in Bollywood has not been eliminated but strategically repackaged. The evolution from \"Choli Ke Peeche\" to \"Besharam Rang\" represents sophisticated adaptation rather than genuine progress, with significant implications for media literacy and feminist discourse in the digital age.", body_text))
    
    # Build PDF
    doc.build(content)
    
    print("✅ COMPLETE VIBE PROJECT REPORT CREATED!")
    print("📄 File: COMPLETE_VIBE_PROJECT_REPORT.pdf")
    print("📚 Includes: Title page, Abstract, Introduction, Literature Review, Research Questions")
    print("📎 References: Methodology and detailed sections in separate PDFs")
    print("🎯 Ready for academic submission!")

if __name__ == "__main__":
    create_complete_report()