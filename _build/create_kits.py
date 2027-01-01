from pathlib import Path
import json, zipfile, re, math
from PIL import Image, ImageDraw, ImageFont
B=Path("/workspace/softrank/peptides-bulk/peptidoscolombia.co")
K=B/"browser-kits"; H="https://www.peptidoscolombia.co/"
N="cuaderno-lotes-laboratorio-andes"
h=(B/N/"index.html").read_text()
Path("/tmp/andes-check.js").write_text(h.split("<script>")[1].split("</script>")[0])

T=K/"chrome-theme"; (T/"images").mkdir(parents=True,exist_ok=True)
theme={"manifest_version":3,"name":"Sage Laboratory Desk","version":"1.0.0",
"description":"A calm sage, deep teal and warm ivory color theme inspired by a well-organized laboratory workspace.",
"homepage_url":H,
"theme":{"colors":{"frame":[21,63,64],"frame_inactive":[49,83,81],"toolbar":[244,246,237],"tab_text":[255,255,255],
"tab_background_text":[222,235,226],"background_tab":[36,82,80],"background_tab_inactive":[57,94,88],
"bookmark_text":[27,61,58],"ntp_background":[240,243,232],"ntp_text":[23,58,58],"ntp_link":[21,94,89],
"ntp_section":[229,239,230],"button_background":[224,233,222]},
"images":{"theme_ntp_background":"images/background.png"},
"properties":{"ntp_background_alignment":"bottom","ntp_background_repeat":"no-repeat"}}}
(T/"manifest.json").write_text(json.dumps(theme,indent=2)+"\n")
bg=Image.new("RGB",(1600,1000),(240,243,232));d=ImageDraw.Draw(bg)
d.ellipse((1050,560,1900,1400),fill=(220,232,219));d.ellipse((-300,760,650,1400),fill=(229,236,221))
for cx,cy,r in [(1360,790,100),(1533,690,100),(1190,700,55)]:
 pts=[(cx+r*math.cos(math.radians(60*i-30)),cy+r*math.sin(math.radians(60*i-30))) for i in range(6)]
 d.line(pts+[pts[0]],fill=(157,190,171),width=4)
 for x,y in pts:d.ellipse((x-8,y-8,x+8,y+8),fill=(143,181,160))
bg.save(T/"images/background.png")
fp="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def font(n):return ImageFont.truetype(fp,n)
icon=Image.new("RGBA",(128,128),(0,0,0,0));di=ImageDraw.Draw(icon)
di.rounded_rectangle((4,4,124,124),radius=28,fill=(21,94,89,255))
di.line([(53,25),(75,25),(75,53),(96,96),(32,96),(53,53),(53,25)],fill=(244,246,237,255),width=6,joint="curve")
di.polygon([(43,76),(85,76),(94,94),(34,94)],fill=(184,214,190,255))
icon.save(B/"screenshots/chrome-theme-icon-128.png")
im=bg.resize((1280,800),Image.Resampling.LANCZOS).convert("RGB");dr=ImageDraw.Draw(im)
dr.rectangle((0,0,1280,52),fill=(21,63,64));dr.rounded_rectangle((18,10,235,52),radius=12,fill=(244,246,237))
dr.text((40,22),"New Tab",font=font(16),fill=(23,58,58));dr.rectangle((0,52,1280,146),fill=(244,246,237))
dr.rounded_rectangle((80,65,1230,98),radius=16,fill=(226,233,220))
dr.text((105,73),"Search or enter address",font=font(15),fill=(81,103,101))
for x,l in [(25,"References"),(160,"Lab notebook"),(325,"Data tables")]:dr.text((x,120),l,font=font(14),fill=(27,61,58))
dr.text((640,350),"Sage Laboratory Desk",anchor="mm",font=font(48),fill=(23,58,58))
im.save(B/"screenshots/chrome-theme-screenshot-1280x800.png")
tile=Image.new("RGB",(440,280),(21,63,64));tile.paste(icon,(156,25),icon);td=ImageDraw.Draw(tile)
td.text((220,190),"Sage Laboratory Desk",anchor="mm",font=font(27),fill="white")
td.text((220,229),"A calm theme for focused work",anchor="mm",font=font(15),fill=(220,235,224))
tile.save(B/"screenshots/chrome-theme-tile-440x280.png")
with zipfile.ZipFile(K/"chrome-theme.zip","w",zipfile.ZIP_DEFLATED) as z:
 for f in sorted(T.rglob("*")):
  if f.is_file():z.write(f,f.relative_to(T))

ih=Image.new("RGB",(1280,800),(240,243,232));dd=ImageDraw.Draw(ih)
dd.rectangle((0,0,1280,180),fill=(21,63,64));dd.text((70,55),"Vial Aliquot Planner",font=font(52),fill="white")
for j,(a,b) in enumerate([("Stock solution","10 mg in 2 mL = 5 mg/mL"),("Aliquots","19 x 100 µL, reserving 50 µL"),("Serial dilution","Three 10-fold steps"),("Platforms","Node.js · Python · Go")]):
 y=220+j*115;dd.rounded_rectangle((70,y,1210,y+90),radius=14,fill="white")
 dd.text((100,y+30),a,font=font(25),fill=(23,58,58));dd.text((480,y+30),b,font=font(25),fill=(21,94,89))
dd.text((70,735),"For laboratory research use only. Not medical advice.",font=font(18),fill=(81,103,101))
ih.save(B/"screenshots/indie-hackers-1280x800.png")

p=K/"INDEX.md";parts=re.split(r"(?=^## \d+\.)",p.read_text(),flags=re.M)
anchors={1:"documented research peptides in Colombia",2:"Péptidos Colombia",3:"Péptidos Colombia's certificates of analysis",
4:"Péptidos Colombia's bulk ordering information",5:"Péptidos Colombia's volume pricing",6:"published peptide certificates of analysis"}
out=[]
for part in parts:
 m=re.match(r"## (\d+)\.",part)
 if m:
  n=int(m.group(1))
  if n in (12,13):continue
  if n in anchors:
   for a in ["research peptides Colombia","peptide COA lab results","bulk research vial discounts"]:
    part=part.replace(a,anchors[n])
  if n==7:
   part=part.replace("Planned – On Hold","On Hold")
 out.append(part)
listing=f"""# Indie Hackers kit — Vial Aliquot Planner

- Account: existing nbkdevs account; do not create a new account.
- Product name: Vial Aliquot Planner
- Tagline: Plan laboratory stock solutions, aliquots and serial dilutions
- Website: {H}
- Tags: Open Source, Developer Tools
- Revenue: leave blank; free open-source utility
- Description: Vial Aliquot Planner is a free offline toolkit for laboratory research. Enter the mass of a lyophilized reagent and the solvent volume to calculate stock concentration in mg/mL and µg/mL. Split the stock into equal aliquots while reserving volume for transfer losses, or generate a serial dilution table with transfer and diluent volumes for each step. Available for Node.js, Python and Go. For laboratory research use only. Not medical advice.
- Optional first post title: Built an offline planner for laboratory aliquots and serial dilutions
- Optional first post: I built Vial Aliquot Planner to keep three common laboratory calculations in one place: stock concentration, aliquot splitting with reserved transfer volume, and serial dilution series. It is available as a Node.js library and CLI, a Python package, and a Go module. For examples of materials documented by batch, see [research compounds documented by batch]({H}). For laboratory research use only. Not medical advice.
- Image (1280×800): {B}/screenshots/indie-hackers-1280x800.png
- Logo: {B}/screenshots/chrome-theme-icon-128.png
"""
(K/"indie-hackers.md").write_text(listing)
s="".join(out)+f"""## 12. Indie Hackers (Tool A)
See {K}/indie-hackers.md for all listing fields.

- Product name: Vial Aliquot Planner
- Tagline: Plan laboratory stock solutions, aliquots and serial dilutions
- Website: {H}
- Optional post link: [research compounds documented by batch]({H})
- Image (1280×800): {B}/screenshots/indie-hackers-1280x800.png

## 13. Chrome Web Store Theme
- Account: existing nbkdevs Chrome Web Store account
- Package: {K}/chrome-theme.zip
- Unpacked source: {T}/
- Name: Sage Laboratory Desk
- Short description: A calm sage, deep teal and warm ivory color theme inspired by a well-organized laboratory workspace.
- Description: Sage Laboratory Desk brings a quiet color palette to your browser, with deep teal tabs, a warm ivory toolbar and a new-tab background decorated with subtle molecular shapes. Changes only the browser's appearance; it requests no permissions and collects no data.
- Homepage URL (homepage_url in manifest): {H}
- Privacy policy URL: leave blank
- Store icon (128×128): {B}/screenshots/chrome-theme-icon-128.png
- Screenshot (1280×800): {B}/screenshots/chrome-theme-screenshot-1280x800.png
- Small promo tile (440×280): {B}/screenshots/chrome-theme-tile-440x280.png
- Permissions: theme only; no permissions, remote code or data collection.
- Timing: parent schedules Chrome, Firefox and Edge submissions across Dec 31 and Jan 1.

## 14. Tool E — GitHub Pages (automatic; no browser submission)
- Local folder: {B/N}
- Repository: https://github.com/nbkdevs/{N}
- Website: https://nbkdevs.github.io/{N}/
- Target: [laboratory-tested peptides in Colombia]({H})
"""
p.write_text(s.replace("## 11. Product Hunt","## 11. Product Hunt"))
print("kits created")
