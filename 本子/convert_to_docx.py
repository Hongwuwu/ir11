"""Convert all markdown files in 交付文档 to .docx"""
import os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor

INPUT_DIR = r"D:\irweb\本子\交付文档"

for fname in sorted(os.listdir(INPUT_DIR)):
    if not fname.endswith('.md'):
        continue

    inpath = os.path.join(INPUT_DIR, fname)
    outpath = os.path.join(INPUT_DIR, fname.replace('.md', '.docx'))

    with open(inpath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    doc = Document()

    # Default font
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(11)
    style.paragraph_format.line_spacing = 1.3

    # Heading styles
    for i in range(1, 5):
        hs = doc.styles[f'Heading {i}']
        hs.font.name = 'Times New Roman'
        hs.font.color.rgb = RGBColor(0, 0, 0)
        hs.font.bold = True
        if i == 1:
            hs.font.size = Pt(18)
        elif i == 2:
            hs.font.size = Pt(15)
        elif i == 3:
            hs.font.size = Pt(13)
        else:
            hs.font.size = Pt(12)

    i = 0
    in_code = False
    in_table = False
    table_rows = []
    code_lines = []

    while i < len(lines):
        line = lines[i].rstrip('\n')

        # Code block
        if line.strip().startswith('```'):
            in_code = not in_code
            if not in_code and code_lines:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(1)
                for cl in code_lines:
                    run = p.add_run(cl + '\n')
                    run.font.name = 'Courier New'
                    run.font.size = Pt(9)
                    run.font.color.rgb = RGBColor(80, 80, 80)
                code_lines = []
            i += 1
            continue

        if in_code:
            code_lines.append(line)
            i += 1
            continue

        # Table
        stripped = line.strip()
        if stripped.startswith('|') and '|' in stripped[1:]:
            cells = [c.strip() for c in stripped.split('|')[1:-1]]
            if all(re.match(r'^[-: ]+$', c) for c in cells):
                i += 1
                continue
            table_rows.append(cells)
            # Look ahead
            if i + 1 < len(lines) and lines[i + 1].strip().startswith('|'):
                i += 1
                continue
            # Create table
            if table_rows:
                nc = max(len(r) for r in table_rows)
                t = doc.add_table(rows=len(table_rows), cols=nc)
                t.style = 'Light Grid Accent 1'
                for ri, row in enumerate(table_rows):
                    for ci in range(nc):
                        txt = row[ci] if ci < len(row) else ''
                        cell = t.rows[ri].cells[ci]
                        cell.text = txt
                        for pp in cell.paragraphs:
                            for rr in pp.runs:
                                rr.font.size = Pt(9)
                table_rows = []
            i += 1
            continue

        # Empty line
        if not line.strip():
            i += 1
            continue

        # Heading
        h_match = re.match(r'^(#{1,4})\s+(.+)', line)
        if h_match:
            level = len(h_match.group(1))
            doc.add_heading(h_match.group(2), level=min(level, 4))
            i += 1
            continue

        # Horizontal rule
        if line.strip() in ('---', '***', '___'):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            run = p.add_run('─' * 60)
            run.font.color.rgb = RGBColor(180, 180, 180)
            run.font.size = Pt(8)
            i += 1
            continue

        # Regular paragraph with inline bold
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        parts = re.split(r'(\*\*[^*]+\*\*|`[^`]+`)', line)
        for part in parts:
            if part.startswith('**') and part.endswith('**'):
                run = p.add_run(part[2:-2])
                run.bold = True
                run.font.size = Pt(11)
            elif part.startswith('`') and part.endswith('`'):
                run = p.add_run(part[1:-1])
                run.font.name = 'Courier New'
                run.font.size = Pt(10)
                run.font.color.rgb = RGBColor(180, 50, 50)
            else:
                run = p.add_run(part)
                run.font.size = Pt(11)

        i += 1

    # Page margins
    for sec in doc.sections:
        sec.top_margin = Cm(2)
        sec.bottom_margin = Cm(2)
        sec.left_margin = Cm(2.5)
        sec.right_margin = Cm(2.5)

    doc.save(outpath)
    print(f'  {os.path.basename(outpath)}')
