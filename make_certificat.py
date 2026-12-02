# -*- coding: utf-8 -*-
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.colors import black, Color
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


def find_font(names):
    here = os.path.dirname(os.path.abspath(__file__))
    dirs = [os.path.join(here, "fonts"),
            os.path.join(os.path.dirname(here), "fonts"),
            r"C:\Windows\Fonts",
            "/Library/Fonts", "/System/Library/Fonts",
            "/usr/share/fonts"]
    for d in dirs:
        for n in names:
            p = os.path.join(d, n)
            if os.path.isfile(p):
                return p
    return None

REG = find_font(["calibri.ttf", "Calibri.ttf", "CALIBRI.TTF"])
BOLD = find_font(["calibrib.ttf", "Calibrib.ttf", "CALIBRIB.TTF"])
if REG and BOLD:
    pdfmetrics.registerFont(TTFont("Certif", REG))
    pdfmetrics.registerFont(TTFont("Certif-Bold", BOLD))
    F, FB = "Certif", "Certif-Bold"
else:
    F, FB = "Helvetica", "Helvetica-Bold"

PAGE_W, PAGE_H = A4  # 210 x 297 mm
M = 18*mm
TOP = PAGE_H - 14*mm
LOGO_H = 15*mm
LOGO_W = LOGO_H * (1120/632)

GREY = Color(0.45, 0.45, 0.45)
LIGHT = Color(0.72, 0.72, 0.72)

c = canvas.Canvas("Certificat_authenticite_Philip_Hanquet.pdf", pagesize=A4)
c.setTitle("Certificat d'authenticité — Philip Hanquet, sculpteur")

# ---------- logo en haut à gauche ----------
c.drawImage("logo-philip-hanquet.png", M, TOP - LOGO_H, width=LOGO_W, height=LOGO_H,
            preserveAspectRatio=True, mask='auto')

# ---------- titre ----------
c.setFillColor(black)
c.setFont(FB, 16)
c.drawString(M, TOP - LOGO_H - 11*mm, "CERTIFICAT  D’AUTHENTICITÉ")
c.setFont(F, 8)
c.setFillColor(GREY)
c.drawString(M, TOP - LOGO_H - 15.5*mm, "Document à conserver")
c.drawRightString(PAGE_W - M, TOP - LOGO_H - 15.5*mm, "Philip Hanquet — Sculpteur")

# ---------- filet ----------
y_rule = TOP - LOGO_H - 19*mm
c.setStrokeColor(black)
c.setLineWidth(0.8)
c.line(M, y_rule, PAGE_W - M, y_rule)

# ---------- colonnes ----------
COL_R_X = PAGE_W/2 + 8*mm
COL_L_W = COL_R_X - 8*mm - M
COL_R_W = PAGE_W - M - COL_R_X

y_head = y_rule - 9*mm
c.setFont(FB, 8.5)
c.setFillColor(black)
c.drawString(M, y_head, "L’ARTISTE")
c.drawString(COL_R_X, y_head, "L’ŒUVRE")
c.setStrokeColor(LIGHT)
c.setLineWidth(0.5)
c.line(M, y_head - 2.2*mm, M + COL_L_W, y_head - 2.2*mm)
c.line(COL_R_X, y_head - 2.2*mm, COL_R_X + COL_R_W, y_head - 2.2*mm)

def label(x, yy, txt):
    c.setFont(F, 6.5)
    c.setFillColor(GREY)
    c.drawString(x, yy, txt)

def field(x, w, txt, yy, gap=12.5*mm):
    label(x, yy, txt)
    c.setStrokeColor(LIGHT)
    c.setLineWidth(0.5)
    c.line(x, yy - 4.5*mm, x + w, yy - 4.5*mm)
    return yy - gap

# ----- colonne gauche : l'artiste -----
yy = y_head - 8*mm
label(M, yy, "NOM DE L’ARTISTE")
c.setFillColor(black)
c.setFont(FB, 11)
c.drawString(M, yy - 7*mm, "Philip Hanquet")
yy -= 14*mm

label(M, yy, "ATTESTATION")
c.setFont(F, 8.5)
c.setFillColor(black)
c.drawString(M, yy - 5*mm, "J’atteste que l’œuvre décrite ci-contre")
yy -= 4*mm
c.drawString(M, yy - 5*mm, "est bien de ma création originale.")
yy -= 13*mm

yy = field(M, COL_L_W, "SIGNATURE DE L’ARTISTE", yy, gap=15*mm)
field(M, COL_L_W, "Fait à ____________________ , le ____ / ____ / ________", yy)

# ----- colonne droite : l'œuvre -----
yy = y_head - 8*mm
for t in ["TITRE DE L’ŒUVRE", "DIMENSIONS (H × L × P)", "TECHNIQUE", "MATÉRIAUX"]:
    yy = field(COL_R_X, COL_R_W, t, yy)
yy = field(COL_R_X, COL_R_W, "DATE DE CRÉATION", yy, gap=13*mm)

label(COL_R_X, yy, "NATURE DE L’ŒUVRE")
c.setFont(FB, 9)
c.setFillColor(black)
c.drawString(COL_R_X, yy - 5.5*mm, "PIÈCE UNIQUE")
yy -= 11*mm

# ---------- filet de clôture ----------
c.setStrokeColor(black)
c.setLineWidth(0.8)
c.line(M, yy + 2*mm, PAGE_W - M, yy + 2*mm)

c.showPage()
c.save()
print("PDF généré avec", F)
