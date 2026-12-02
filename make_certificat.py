# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black

PAGE_W, PAGE_H = A4  # 210 x 297 mm

BOX_L, BOX_R = 13*mm, PAGE_W - 13*mm
BOX_T = PAGE_H - 12*mm          # bord haut du cadre
BOX_B = BOX_T - 136*mm          # demi-page ~148 mm, cadre un peu moins haut

c = canvas.Canvas("Certificat_authenticite_Philip_Hanquet.pdf", pagesize=A4)
c.setTitle("Certificat d'authenticité — Philip Hanquet, sculpteur")

# ---------- cadre double ----------
c.setLineWidth(1.6)
c.rect(BOX_L, BOX_B, BOX_R-BOX_L, BOX_T-BOX_B)
c.setLineWidth(0.5)
d = 1.8*mm
c.rect(BOX_L+d, BOX_B+d, BOX_R-BOX_L-2*d, BOX_T-BOX_B-2*d)

PAD = 9*mm
IN_L, IN_R = BOX_L+PAD, BOX_R-PAD
IN_T, IN_B = BOX_T-PAD, BOX_B+PAD

# ---------- logo (réduit, centré) ----------
LOGO_H = 17*mm
logo_w = LOGO_H * 863/833
c.drawImage("logo-philip-hanquet.png", PAGE_W/2 - logo_w/2, IN_T - LOGO_H,
            width=logo_w, height=LOGO_H, preserveAspectRatio=True, mask='auto')

# ---------- titre ----------
y = IN_T - LOGO_H - 8*mm
c.setFont("Times-Bold", 17)
c.drawCentredString(PAGE_W/2, y, "CERTIFICAT D'AUTHENTICITÉ")
y -= 5.2*mm
c.setFont("Times-Italic", 9)
c.drawCentredString(PAGE_W/2, y, "Document à conserver")
y -= 3*mm
c.setLineWidth(0.5)
c.line(PAGE_W/2 - 30*mm, y, PAGE_W/2 + 30*mm, y)

# ---------- colonnes ----------
y -= 8*mm
COL_L_X, COL_R_X = IN_L, PAGE_W/2 + 6*mm
COL_L_W = PAGE_W/2 - 6*mm - IN_L
COL_R_W = IN_R - COL_R_X

def header(x, w, txt):
    c.setFont("Times-Bold", 10.5)
    c.drawString(x, y, txt)
    c.setLineWidth(0.6)
    c.line(x, y-1.6*mm, x+w, y-1.6*mm)

header(COL_L_X, COL_L_W, "L'AUTEUR")
header(COL_R_X, COL_R_W, "L'ŒUVRE")

def line(x, w, yl):
    c.setLineWidth(0.4)
    c.line(x, yl, x+w, yl)

def field(x, w, label, yy, gap=11.5*mm, bold=False):
    c.setFont("Times-Bold" if bold else "Times-Roman", 7.5)
    c.drawString(x, yy, label)
    line(x, w, yy - 4.2*mm)
    return yy - gap

# ----- colonne gauche : l'auteur -----
yy = y - 7*mm
c.setFont("Times-Roman", 7.5)
c.drawString(COL_L_X, yy, "NOM DE L'ARTISTE")
line(COL_L_X, COL_L_W, yy - 4.2*mm)
c.setFont("Times-Italic", 12)
c.drawString(COL_L_X + 1.5*mm, yy - 9.6*mm, "Philip Hanquet")
yy -= 15.5*mm

c.setFont("Times-Roman", 7.5)
txt = "ATTESTE QUE L'ŒUVRE DÉCRITE CI-CONTRE"
c.drawString(COL_L_X, yy, txt)
yy -= 3.9*mm
c.drawString(COL_L_X, yy, "EST BIEN DE SA CRÉATION ORIGINALE")
yy -= 4.2*mm
line(COL_L_X, COL_L_W*0.7, yy)
yy -= 12*mm

yy = field(COL_L_X, COL_L_W, "SIGNATURE DE L'ARTISTE", yy, gap=13*mm)
field(COL_L_X, COL_L_W, "LIEU ET DATE DE DÉLIVRANCE DU CERTIFICAT", yy)

# ----- colonne droite : l'œuvre -----
yy = y - 7*mm
for label in ["TITRE DE L'ŒUVRE", "DIMENSIONS (H × L × P)", "TECHNIQUE",
              "MATÉRIAUX", "DATE DE CRÉATION"]:
    yy = field(COL_R_X, COL_R_W, label, yy)
field(COL_R_X, COL_R_W, "PIÈCE UNIQUE — EXEMPLAIRE N° 1/1", yy, bold=True)

c.showPage()
c.save()
print("PDF généré")
