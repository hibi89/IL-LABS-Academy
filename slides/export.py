import json
from pathlib import Path
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
d=Path(__file__).parent
p=Presentation()
p.slide_width,p.slide_height=Pt(960),Pt(540)
for i,row in enumerate(json.loads((d/'lessons.json').read_text(encoding='utf8'))):
 s=p.slides.add_slide(p.slide_layouts[6])
 dark=i in (0,11)
 fill=s.background.fill
 fill.solid()
 fill.fore_color.rgb=RGBColor.from_string('102F49' if dark else 'F4F7F8')
 for k,(y,h,size) in enumerate([(42,41,14),(108,88,32),(232,75,23),(333,135,19)]):
  t=s.shapes.add_textbox(Pt(57),Pt(y),Pt(837),Pt(h)).text_frame
  t.word_wrap=True
  t.text=row[k]
  f=t.paragraphs[0].font
  f.name='Malgun Gothic'
  f.size=Pt(size)
  f.bold=k<3
  f.color.rgb=RGBColor.from_string((['76E3D6','FFFFFF','76E3D6','FFFFFF'] if dark else ['006C62','102F49','006C62','244362'])[k])
 s.notes_slide.notes_text_frame.text=row[4]
p.save(d/'IL_LABS_AX.pptx')
assert len(Presentation(d/'IL_LABS_AX.pptx').slides)==12
