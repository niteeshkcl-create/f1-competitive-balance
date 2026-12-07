import base64,io,re,textwrap
from pathlib import Path
import nbformat,mistune
from bs4 import BeautifulSoup
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate,Paragraph,Preformatted,Spacer,Image,PageBreak
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import matplotlib
from reportlab.lib.colors import HexColor
from PIL import Image as PILImage
root=Path(__file__).resolve().parents[1]
nb=nbformat.read(root/'F1_Final_Report.ipynb',as_version=4)
font_dir=Path(matplotlib.get_data_path())/'fonts/ttf'
for name,file in [('ReportSans','DejaVuSans.ttf'),('ReportBold','DejaVuSans-Bold.ttf'),('ReportItalic','DejaVuSans-Oblique.ttf'),('ReportBoldItalic','DejaVuSans-BoldOblique.ttf'),('ReportMono','DejaVuSansMono.ttf')]:
 pdfmetrics.registerFont(TTFont(name,str(font_dir/file)))
pdfmetrics.registerFontFamily('ReportSans',normal='ReportSans',bold='ReportBold',italic='ReportItalic',boldItalic='ReportBoldItalic')
styles=getSampleStyleSheet()
styles['Normal'].fontName='ReportSans'
styles['Normal'].fontSize=10
styles['Normal'].leading=14
styles['Normal'].spaceAfter=7
for name in ['Title','Heading1','Heading2','Heading3']:
 styles[name].textColor=HexColor('#173247')
 styles[name].fontName='ReportBold'
 styles[name].keepWithNext=True
styles.add(ParagraphStyle(name='CodeF1',fontName='ReportMono',fontSize=7.2,leading=9,spaceBefore=5,spaceAfter=8,backColor=HexColor('#F1F4F6'),borderPadding=5))
styles.add(ParagraphStyle(name='OutputF1',fontName='ReportMono',fontSize=7.2,leading=9,spaceAfter=8))
styles.add(ParagraphStyle(name='CellF1',fontName='ReportBold',fontSize=8,leading=11,textColor=HexColor('#687780'),spaceBefore=8,spaceAfter=2,keepWithNext=True))
styles.add(ParagraphStyle(name='AppendixBody',parent=styles['Normal'],fontSize=9.5,leading=12.3,spaceAfter=5))
story=[]
in_appendix=False
def safe_html(text):
 soup=BeautifulSoup(text,'html.parser')
 for t in soup.find_all(['em','strong']): t.name={'em':'i','strong':'b'}[t.name]
 for t in soup.find_all('a'):
  t.name='link';t['color']='#175F84'
  for key in list(t.attrs):
   if key not in ['href','color']:del t.attrs[key]
 return str(soup)
for number,cell in enumerate(nb.cells,1):
 if cell.cell_type=='markdown':
  if cell.source.startswith('## Appendix A'):in_appendix=True
  body_style=styles['AppendixBody'] if in_appendix else styles['Normal']
  soup=BeautifulSoup(mistune.html(cell.source),'html.parser')
  for el in soup.children:
   if not getattr(el,'name',None): continue
   if el.name in ['h1','h2','h3','h4']:
    style={'h1':'Title','h2':'Heading1','h3':'Heading2','h4':'Heading3'}[el.name]
    story.append(Paragraph(safe_html(el.decode_contents()),styles[style]))
   elif el.name in ['ol','ul']:
    for j,li in enumerate(el.find_all('li',recursive=False),1):
     story.append(Paragraph((str(j)+'. ' if el.name=='ol' else '- ')+safe_html(li.decode_contents()),body_style))
   else:story.append(Paragraph(safe_html(el.decode_contents()),body_style))
 else:
  story.append(Paragraph(f'Code cell {cell.execution_count or number}',styles['CellF1']))
  lines=[]
  for line in cell.source.splitlines():
   lines.extend(textwrap.wrap(line,width=98,replace_whitespace=False,drop_whitespace=False,subsequent_indent='    ') or [''])
  story.append(Preformatted(escape('\n'.join(lines)),styles['CodeF1']))
  for output in cell.get('outputs',[]):
   if output.output_type=='stream':
    text=output.text
   elif output.output_type in ['display_data','execute_result']:
    if 'image/png' in output.data:
     data=base64.b64decode(output.data['image/png'])
     im=PILImage.open(io.BytesIO(data));w,h=im.size
     scale=min(510/w,420/h)
     story.append(Image(io.BytesIO(data),width=w*scale,height=h*scale))
     story.append(Spacer(1,8))
     continue
    text=output.data.get('text/plain','')
   else:raise RuntimeError('Notebook contains an error output')
   lines=[]
   for line in text.splitlines():
    lines.extend(textwrap.wrap(line,width=105,replace_whitespace=False,drop_whitespace=False) or [''])
   story.append(Preformatted(escape('\n'.join(lines)),styles['OutputF1']))
def footer(c,d):
 c.setFont('ReportSans',8);c.setFillColor(HexColor('#687780'))
 c.drawString(48,24,'DATA 512 | Niteesh Kumar and Sowmya Dadheech')
 c.drawRightString(564,24,str(d.page))
doc=SimpleDocTemplate(str(root/'F1_Final_Report.pdf'),pagesize=(612,792),leftMargin=48,rightMargin=48,topMargin=42,bottomMargin=42,title='Who Gets to Win? F1 final report',author='Niteesh Kumar and Sowmya Dadheech')
doc.build(story,onFirstPage=footer,onLaterPages=footer)
print('Notebook PDF exported')
