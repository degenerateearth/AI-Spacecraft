"""Generate EC-030 full-scale educational *visual* inspection sheet.
This is neither a fit gauge nor a mount. Uses ReportLab, deterministic PDF.
"""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import landscape, letter
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, black

OUT = Path(__file__).with_name("passive-inspection-letter.pdf")
c = canvas.Canvas(str(OUT), pagesize=landscape(letter), invariant=1)
c.setTitle("Degen-1 passive frame inspection - EC-030")
c.setAuthor("Degen-1 educational project")
ink = HexColor("#253448")
light = HexColor("#d4e0ee")

def txt(x,y,t,size=10,bold=False):
    c.setFillColor(ink)
    c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    c.drawString(x*mm,y*mm,t)

def center(x,y,t,size=10,bold=False):
    c.setFillColor(ink)
    c.setFont("Helvetica-Bold" if bold else "Helvetica",size)
    c.drawCentredString(x*mm,y*mm,t)

def line(x1,y1,x2,y2):
    c.line(x1*mm,y1*mm,x2*mm,y2*mm)

def box(x,y,w,h,fill=False):
    c.rect(x*mm,y*mm,w*mm,h*mm,stroke=1,fill=int(fill))

def header(page, title):
    txt(13,201,"DEGEN-1   /   EDUCATIONAL DESK BUILD",12,True)
    txt(13,190,title,21,True)
    txt(13,181,"Print Letter landscape at actual size (100%); no fit-to-page. Verify both 50 mm bars before use.",10)
    txt(13,10,f"EC-030 / Rev A / page {page} of 2  |  Ground-only passive plastic reference; no load, powered parts or flight use.",9)
    c.setStrokeColor(ink); c.setLineWidth(.7)

def calibration(x,y):
    line(x,y,x+50,y); line(x,y,x,y+50)
    for v in (0,50):
        line(x+v,y-2,x+v,y+2)
        line(x-2,y+v,x+2,y+v)
    txt(x+9,y+2,"50 mm",9)
    txt(x+2,y+25,"50 mm",9)

def ring(x,y,upper):
    # This is an envelope illustration, not a profile. Both +Z viewed.
    c.setDash(4,3); box(x,y,100,100); c.setDash()
    c.setFillColor(light)
    for dx,dy,label in [(0,0,"R3"),(81.5,0,"R1"),(0,76.5,"R2"),(81.5,76.5,"R4")]:
        c.setFillColor(light); box(x+dx,y+dy,18.5,23.5,True)
        center(x+dx+9.25,y+dy+10,label,10,True)
    center(x+50,y+92,"BP5" if upper else "BP1",11,True)
    center(x+50,y+5,"BP2",11,True)
    txt(x+3,y+48,"BP4" if upper else "BP3",9,True)
    txt(x+85,y+48,"BP4" if upper else "BP3",9,True)
    center(x+50,y+60,"+Y up / +X right",10)
    center(x+50,y+49,"100 x 100 mm",13,True)
    center(x+50,y+37,"outer envelope only",10)
    center(x+50,y+104,"UPPER (+Z)" if upper else "LOWER (-Z)",13,True)

header(1,"End-ring visual reference")
ring(20,65,False); ring(159,65,True)
txt(13,53,"Both views look from +Z; do not mirror the lower ring. Compare a photograph / ruler with these labels.",10)
txt(13,45,"Do not stand the model on either end. No mating profiles, fastener holes, tolerance gauge or structural test.",10)
txt(13,35,"Measured lower width: __________ mm    height: __________ mm     upper width: __________ mm    height: __________ mm",10)
txt(13,27,"Result (PASS / FAIL / NOT RUN): __________________    Photo / record ID: ____________________________________",10)
# Independent scale marks in central vertical gap, avoiding drawings.
# Actual calibration below heading in page 2; page 1 has its own scale bars,
# placed horizontally and vertically on margins, outside envelope.
line(20,20,70,20); line(20,18,20,22); line(70,18,70,22)
txt(37,23,"50 mm",8)
line(9,65,9,115); line(7,65,11,65); line(7,115,11,115)
c.saveState(); c.translate(6*mm,84*mm); c.rotate(90); c.setFont("Helvetica",8); c.drawString(0,0,"50 mm"); c.restoreState()
c.showPage()

header(2,"Loose-part length and inventory")
txt(13,168,"Use the lines beside loose parts on the flat workbench. They are nominal lengths, not mating drawings.",10)
for y,length,label in [(149,113.5,"R1 / R2"),(132,111.5,"R3 / R4"),(115,83,"BP1-BP5 (8 bars)")]:
    line(20,y,20+length,y); line(20,y-3,20,y+3); line(20+length,y-3,20+length,y+3)
    txt(20,y+4,f"{label}   |   {length:g} mm",11,True)
txt(13,99,"Actual lengths (mm) / condition:",11,True)
txt(13,90,"R1 ______    R2 ______    R3 ______    R4 ______    BP1 ______    BP2s ______ / ______",10)
txt(13,82,"BP3s ______ / ______    BP4s ______ / ______    BP5 ______     Brackets present ______ / 8",10)
txt(13,70,"Printed pieces counted: ____ / 20     Wrong / warped / damaged parts: ______________________",10)
txt(13,58,"One rail + two brackets pass: ______________     First BP2 free placement pass: ______________",10)
txt(13,46,"Printer / filament / profile: ________________________  Actual print cost: __________________",10)
txt(13,34,"Evidence photo / date / commit: _____________________________________________________",10)
txt(13,23,"Leave unsupported or blocked parts separate. Record failures; no force-fit, cutting, glue, screws or rework.",9)
calibration(209,110)
c.showPage()
c.save()
print(OUT)
