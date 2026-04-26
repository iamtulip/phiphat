import re, os

with open('d:/phiphat/my_workbook.tex', 'r', encoding='utf-8') as f:
    lines = f.readlines()

def join(line_list):
    return ''.join(line_list)

def transform_headings(text):
    result_lines = []
    for line in text.split('\n'):
        s = line.strip()
        # Subsection: \textbf{X.Y.Z Title}
        m = re.match(r'^\\textbf\{(\d+\.\d+\.\d+)\s+(.+)\}$', s)
        if m:
            result_lines.append(f'\\subsection{{{m.group(2)}}}')
            continue
        # Section: \textbf{X.Y Title}
        m = re.match(r'^\\textbf\{(\d+\.\d+)\s+(.+)\}$', s)
        if m:
            result_lines.append(f'\\section{{{m.group(2)}}}')
            continue
        # Split section: \textbf{X.Y} \textbf{Title}
        m = re.match(r'^\\textbf\{(\d+\.\d+)\}\s+\\textbf\{(.+)\}$', s)
        if m:
            result_lines.append(f'\\section{{{m.group(2)}}}')
            continue
        result_lines.append(line.rstrip('\n'))
    return '\n'.join(result_lines)

def make_chapter(line_list, chapter_title):
    text = join(line_list)
    # Remove \textbf{บทที่ X} and \textbf{Title} header block at the start
    text = re.sub(r'^\s*\\textbf\{บทที่\s+\d+\}\s*\n+\\textbf\{[^}]+\}\s*\n+', '', text)
    text = transform_headings(text)
    return f'\\chapter{{{chapter_title}}}\n\n' + text

os.makedirs('d:/phiphat/frontmatter', exist_ok=True)
os.makedirs('d:/phiphat/chapters', exist_ok=True)
os.makedirs('d:/phiphat/backmatter', exist_ok=True)

# ---- main.tex ----
preamble = join(lines[:80])
preamble = preamble.replace(']{report}', ']{book}')
preamble = re.sub(r'\\setcounter\{secnumdepth\}\{-\\maxdimen\}[^\n]*\n', '', preamble)
preamble = preamble.replace('\\author{}\n', '')
preamble = preamble.replace('\\date{}\n', '')

main_content = r"""\begin{document}

\frontmatter
\input{frontmatter/titlepage}
\tableofcontents
\listoftables
\listoffigures

\input{frontmatter/preface}
\input{frontmatter/acknowledgement}

\mainmatter
\input{chapters/chapter01}
\input{chapters/chapter02}
\input{chapters/chapter03}
\input{chapters/chapter04}
\input{chapters/chapter05}

\backmatter
\input{backmatter/bibliography}
\appendix
\input{backmatter/appendix}
\input{backmatter/author}

\end{document}
"""

with open('d:/phiphat/main.tex', 'w', encoding='utf-8') as f:
    f.write(preamble + '\n' + main_content)
print("Created: main.tex")

# ---- titlepage.tex ----
titlepage = r"""\begin{titlepage}
\centering
\vspace*{3cm}

{\Large\bfseries คู่มือปฏิบัติงาน}\\[0.8cm]
{\Large\bfseries การจัดการการผลิตน้ำประปา}\\[0.8cm]
{\Large\bfseries มหาวิทยาลัยสงขลานครินทร์ วิทยาเขตปัตตานี}\\[2.5cm]

{\large\bfseries โดย}\\[0.8cm]
{\large\bfseries นายพิพัฒน์ โพธิ์แก้ว}\\[0.5cm]
{\normalsize\bfseries วิศวกร}\\[0.3cm]
{\normalsize\bfseries งานอาคารสถานที่และสิ่งแวดล้อม}\\[0.3cm]
{\normalsize\bfseries กองกายภาพและสิ่งแวดล้อมวิทยาเขตปัตตานี}\\[2.5cm]

{\normalsize\bfseries มหาวิทยาลัยสงขลานครินทร์ 2568}
\end{titlepage}
"""
with open('d:/phiphat/frontmatter/titlepage.tex', 'w', encoding='utf-8') as f:
    f.write(titlepage)
print("Created: frontmatter/titlepage.tex")

# ---- preface.tex (skip \textbf{คำนำ} at index 103, start from 104) ----
preface_body = join(lines[104:146])
preface = '\\chapter*{คำนำ}\n\\addcontentsline{toc}{chapter}{คำนำ}\n\n' + preface_body
with open('d:/phiphat/frontmatter/preface.tex', 'w', encoding='utf-8') as f:
    f.write(preface)
print("Created: frontmatter/preface.tex")

# ---- acknowledgement.tex (skip \textbf{กิตติกรรมประกาศ} at index 147) ----
ack_body = join(lines[148:175])
ack = '\\chapter*{กิตติกรรมประกาศ}\n\\addcontentsline{toc}{chapter}{กิตติกรรมประกาศ}\n\n' + ack_body
with open('d:/phiphat/frontmatter/acknowledgement.tex', 'w', encoding='utf-8') as f:
    f.write(ack)
print("Created: frontmatter/acknowledgement.tex")

# lines 177-297 (manual TOC) are SKIPPED

# ---- chapters ----
with open('d:/phiphat/chapters/chapter01.tex', 'w', encoding='utf-8') as f:
    f.write(make_chapter(lines[298:412], 'บทนำ'))
print("Created: chapters/chapter01.tex")

with open('d:/phiphat/chapters/chapter02.tex', 'w', encoding='utf-8') as f:
    f.write(make_chapter(lines[412:634], 'บทบาทหน้าที่ความรับผิดชอบ'))
print("Created: chapters/chapter02.tex")

with open('d:/phiphat/chapters/chapter03.tex', 'w', encoding='utf-8') as f:
    f.write(make_chapter(lines[634:908], 'หลักเกณฑ์วิธีการปฏิบัติงานและเงื่อนไข'))
print("Created: chapters/chapter03.tex")

with open('d:/phiphat/chapters/chapter04.tex', 'w', encoding='utf-8') as f:
    f.write(make_chapter(lines[908:1773], 'เทคนิคในการปฏิบัติงาน'))
print("Created: chapters/chapter04.tex")

with open('d:/phiphat/chapters/chapter05.tex', 'w', encoding='utf-8') as f:
    f.write(make_chapter(lines[1773:2065], 'ปัญหาอุปสรรคและแนวทางในการแก้ไขและพัฒนางาน'))
print("Created: chapters/chapter05.tex")

# ---- backmatter ----
# bibliography: skip \textbf{บรรณานุกรม} at index 2065, start from 2066
bib_body = join(lines[2066:2131])
bib = '\\chapter*{บรรณานุกรม}\n\\addcontentsline{toc}{chapter}{บรรณานุกรม}\n\n' + bib_body
with open('d:/phiphat/backmatter/bibliography.tex', 'w', encoding='utf-8') as f:
    f.write(bib)
print("Created: backmatter/bibliography.tex")

# appendix: skip \textbf{ภาคผนวก} at index 2131, start from 2132
app_body = join(lines[2132:2169])
app_body = re.sub(r'^\\textbf\{(ภาคผนวก\s+[ก-ฮ][^}]*)\}', r'\\section{\1}', app_body, flags=re.MULTILINE)
app = '\\chapter*{ภาคผนวก}\n\\addcontentsline{toc}{chapter}{ภาคผนวก}\n\n' + app_body
with open('d:/phiphat/backmatter/appendix.tex', 'w', encoding='utf-8') as f:
    f.write(app)
print("Created: backmatter/appendix.tex")

# author: skip \textbf{ประวัติผู้เขียน} at index 2169, end before \end{document} at 2264
author_body = join(lines[2170:2264])
author = '\\chapter*{ประวัติผู้เขียน}\n\\addcontentsline{toc}{chapter}{ประวัติผู้เขียน}\n\n' + author_body
with open('d:/phiphat/backmatter/author.tex', 'w', encoding='utf-8') as f:
    f.write(author)
print("Created: backmatter/author.tex")

print("\nAll files created successfully!")
