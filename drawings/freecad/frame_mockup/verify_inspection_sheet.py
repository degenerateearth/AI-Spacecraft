"""Check encoded PDF page dimensions, labelled references and calibration lines.
Physical print verification remains separate. Requires PyMuPDF (fitz).
"""
from pathlib import Path
from collections import Counter
import fitz

p = Path(__file__).with_name("passive-inspection-letter.pdf")
doc = fitz.open(p)
assert len(doc) == 2
def mm(v):
    return round(v*25.4/72,2)
for i,page in enumerate(doc):
    assert (page.rect.width,page.rect.height)==(792,612)
    lines=Counter()
    squares=0
    for d in page.get_drawings():
        for el in d['items']:
            if el[0]=='l':
                a,b=el[1:]
                n=mm(a.distance_to(b))
                if n >= 45:
                    direction = 'h' if abs(a.y-b.y)<.005 else 'v' if abs(a.x-b.x)<.005 else 'diagonal'
                    lines[(direction,n)]+=1
            elif el[0]=='re':
                r=el[1]
                if (mm(r.width),mm(r.height))==(100,100):
                    squares+=1
    want=Counter({('h',50):1,('v',50):1})
    if i==1:
        want.update({('h',113.5):1,('h',111.5):1,('h',83):1})
    assert lines==want,(i,lines)
    assert squares==(2 if i==0 else 0)
    text=page.get_text()
    required=(['LOWER (-Z)','UPPER (+Z)','BP1','BP5','BP2','BP3','BP4','100 x 100 mm']
              if i==0 else ['113.5 mm','111.5 mm','83 mm','20','Brackets present'])
    for label in required+['50 mm','100%','Ground-only']:
        assert label in text, (i,label)
    # PDF text and vector bounds within page; printer margins still untested.
    for b in page.get_text('blocks'):
        assert page.rect.contains(fitz.Rect(b[:4])),(i,b[:4])
    for drawing in page.get_drawings():
        assert page.rect.contains(drawing['rect'])
    print(f"Page {i+1}: Letter, {dict(lines)}, 100 mm squares={squares}")
print("PASS: digital inspection sheet. Physical print remains NOT RUN.")
