import os
import re
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, ListFlowable, ListItem
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, 'output')
MD_PATH = os.path.join(OUTPUT_DIR, 'Media_Planning_Report.md')
PDF_PATH = os.path.join(OUTPUT_DIR, 'Media_Planning_Report_Converted.pdf')

def get_custom_styles():
    """Define styles matching the original report aesthetics"""
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=26,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=30,
        alignment=TA_CENTER,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=16,
        textColor=colors.HexColor('#7f8c8d'),
        spaceAfter=40,
        alignment=TA_CENTER,
        fontName='Helvetica'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        textColor=colors.HexColor('#2980b9'),
        spaceAfter=16,
        spaceBefore=24,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=12,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )
    
    heading3_style = ParagraphStyle(
        'CustomHeading3',
        parent=styles['Heading3'],
        fontSize=12,
        textColor=colors.HexColor('#34495e'),
        spaceAfter=10,
        spaceBefore=10,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['BodyText'],
        fontSize=11,
        textColor=colors.HexColor('#333333'),
        spaceAfter=12,
        alignment=TA_JUSTIFY,
        leading=15
    )
    
    bullet_style = ParagraphStyle(
        'CustomBullet',
        parent=styles['BodyText'],
        fontSize=11,
        textColor=colors.HexColor('#333333'),
        leftIndent=20,
        spaceAfter=8,
        leading=15
    )
    
    return {
        'Title': title_style,
        'Subtitle': subtitle_style,
        'H1': heading1_style,
        'H2': heading2_style,
        'H3': heading3_style,
        'Body': body_style,
        'Bullet': bullet_style
    }

def parse_inline_formatting(text):
    """Convert Markdown inline formatting to ReportLab XML tags"""
    # Bold: **text** -> <b>text</b>
    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
    # Italic: *text* -> <i>text</i>
    text = re.sub(r'\*(.*?)\*', r'<i>\1</i>', text)
    return text

def create_table_from_lines(lines, styles):
    """Parse markdown table lines into ReportLab Table"""
    data = []
    for line in lines:
        # Remove outer pipes and split
        row = [cell.strip() for cell in line.strip('|').split('|')]
        data.append(row)
    
    if not data:
        return None

    # Determine table style based on content (heuristic)
    # If first row looks like headers
    
    # Basic styling
    t = Table(data)
    
    # Default style
    ts = [
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('GRID', (0, 0), (-1, -1), 1, colors.grey),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]
    
    # Check if it's the budget table or KPI table to apply specific colors
    if 'Allocation' in data[0] or 'Primary KPI' in data[0]:
        header_color = colors.HexColor('#2980b9') if 'Allocation' in data[0] else colors.HexColor('#8e44ad')
        ts.extend([
            ('BACKGROUND', (0, 0), (-1, 0), header_color),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#ecf0f1')),
            ('GRID', (0, 0), (-1, -1), 1, colors.white),
        ])
    
    t.setStyle(TableStyle(ts))
    return t

def convert_md_to_pdf():
    print(f"Reading Markdown file: {MD_PATH}")
    
    with open(MD_PATH, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    styles = get_custom_styles()
    elements = []
    
    # State variables
    in_table = False
    table_lines = []
    
    for line in lines:
        line = line.strip()
        
        # Skip separator lines in tables
        if re.match(r'^\|?\s*:?-+:?\s*\|', line):
            continue
            
        # Table handling
        if line.startswith('|'):
            in_table = True
            table_lines.append(line)
            continue
        else:
            if in_table:
                # End of table
                t = create_table_from_lines(table_lines, styles)
                if t:
                    elements.append(t)
                    elements.append(Spacer(1, 12))
                in_table = False
                table_lines = []
        
        if not line:
            continue
            
        # Headers
        if line.startswith('# '):
            text = parse_inline_formatting(line[2:])
            elements.append(Paragraph(text, styles['Title']))
        elif line.startswith('## '):
            text = parse_inline_formatting(line[3:])
            elements.append(Paragraph(text, styles['H1']))
        elif line.startswith('### '):
            text = parse_inline_formatting(line[4:])
            elements.append(Paragraph(text, styles['H2']))
            
        # Images
        elif line.startswith('!['):
            match = re.search(r'\!\[(.*?)\]\((.*?)\)', line)
            if match:
                img_path = match.group(2)
                full_img_path = os.path.join(OUTPUT_DIR, img_path)
                if os.path.exists(full_img_path):
                    # Resize logic could be improved, but fixed width is safe
                    img = Image(full_img_path, width=5*inch, height=3*inch, kind='proportional')
                    elements.append(img)
                    elements.append(Spacer(1, 12))
                else:
                    print(f"Warning: Image not found: {full_img_path}")
                    
        # Lists
        elif line.startswith('* ') or line.startswith('- '):
            text = parse_inline_formatting(line[2:])
            elements.append(Paragraph(f"• {text}", styles['Bullet']))
            
        # Horizontal Rule
        elif line.startswith('---'):
            elements.append(PageBreak())
            
        # Normal Text
        else:
            text = parse_inline_formatting(line)
            # Check if it looks like a subtitle (bold line at start)
            if text.startswith('**') and text.endswith('**') and len(text) < 50:
                 elements.append(Paragraph(text, styles['Subtitle']))
            else:
                elements.append(Paragraph(text, styles['Body']))
                
    # Flush any remaining table
    if in_table:
        t = create_table_from_lines(table_lines, styles)
        if t:
            elements.append(t)

    # Build PDF
    doc = SimpleDocTemplate(PDF_PATH, pagesize=letter,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=72)
    
    doc.build(elements)
    print(f"PDF generated successfully: {PDF_PATH}")

if __name__ == '__main__':
    try:
        convert_md_to_pdf()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
