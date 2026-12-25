# Membuat font "Tambo Alam" untuk aksara Minangkabau versi Tambo Alam (belum ada di Unicode).
# Huruf disimpan di Private Use Area U+E000–U+E014. Bentuknya digambar ulang dari tabel huruf
# yang dimuat blog Writing Tradition Project ("Menelisik Aksara Minangkabau", 2018).
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 74          # tebal goresan
LEBAR = 640         # lebar setiap huruf; tanda vokal digambar relatif terhadap pusat huruf sebelumnya (x = -320)

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'TamboAlam-Regular', 'Tambo Alam', 'Tambo Alam Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 900, 300
f.os2_winascent, f.os2_windescent = 960, 320
f.hhea_ascent, f.hhea_descent = 960, -320
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 900, -300, 0

def garis(g, jalur):
    """jalur: daftar goresan; setiap goresan daftar titik. Titik (x, y) = garis lurus,
    ('c', x1, y1, x2, y2, x, y) = kurva kubik."""
    pen = g.glyphPen()
    for gores in jalur:
        x0, y0 = gores[0]; pen.moveTo((x0, y0))
        for t in gores[1:]:
            if t[0] == 'c': pen.curveTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: pen.lineTo(t)
        pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'round', 'round')
    g.removeOverlap()

def titik(g, x, y, r=46):
    pen = g.glyphPen(replace=False)
    k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()
    pen = None

HURUF = {
    # nama: (kode, goresan)
    'a':   (0xE000, [[(110, 560), ('c', 150, 430, 230, 330, 300, 300)], [(490, 560), ('c', 450, 430, 370, 330, 300, 300)], [(300, 300), (300, 0)]]),
    'ba':  (0xE001, [[(115, 480), ('c', 115, 530, 140, 555, 190, 555), (505, 560)], [(305, 556), (295, 0)]]),
    'ta':  (0xE002, [[(90, 270), ('c', 230, 285, 370, 300, 515, 320)]]),
    'sa':  (0xE003, [[(105, 555), (470, 560), ('c', 450, 330, 360, 140, 220, 0)]]),
    'ga':  (0xE004, [[(170, 500), (415, 520), ('c', 415, 330, 360, 150, 250, 40)]]),
    'da':  (0xE005, [[(140, 530), ('c', 380, 610, 470, 380, 250, 300)], [(250, 300), ('c', 500, 250, 450, -40, 130, 30)]]),
    'ma':  (0xE006, [[(90, 545), (330, 550), ('c', 310, 330, 250, 140, 140, 0)], [(455, 500), (560, 505)]]),
    'ka':  (0xE007, [[(115, 330), ('c', 115, 470, 140, 555, 210, 555), (505, 560)], [(320, 556), (305, 0)]]),
    'na':  (0xE008, [[(130, 0), (130, 545), (475, 545), (475, 0)]]),
    'wa':  (0xE009, [[(110, 545), ('c', 210, 430, 350, 230, 335, 100), ('c', 325, 0, 215, 0, 225, 95), ('c', 245, 260, 400, 450, 500, 545)]]),
    'ha':  (0xE00A, [[(80, 470), ('c', 85, 560, 140, 570, 140, 480), (140, 0), (470, 545), (475, 0)]]),
    'pa':  (0xE00B, [[(105, 560), (300, 0), (495, 560)]]),
    'la':  (0xE00C, [[(130, 440), ('c', 170, 600, 470, 580, 400, 390), (150, 40), (480, 40)]]),
    'ra':  (0xE00D, [[(455, 570), (110, 120), (520, 120), (350, 330)]]),
    'nga': (0xE00E, [[(150, 470), ('c', 70, 540, 120, 620, 185, 545), ('c', 140, 330, 140, 40, 245, 40), ('c', 335, 40, 310, 280, 315, 300),
                      ('c', 320, 280, 330, 40, 420, 40), ('c', 530, 40, 515, 300, 480, 520)]]),
}
for nama, (kode, jalur) in HURUF.items():
    g = f.createChar(kode, 'mk.' + nama.replace('a', 'a', 1))
    garis(g, jalur)
    g.width = LEBAR

# Tanda vokal: tanpa lebar, digambar di atas/bawah huruf sebelumnya
def tanda(kode, nama, buat):
    g = f.createChar(kode, nama); buat(g); g.width = 0
tanda(0xE010, 'mk.i', lambda g: titik(g, -320, 700))
tanda(0xE011, 'mk.u', lambda g: titik(g, -320, -150))
def tanda_e(g):
    garis(g, [[(-395, 705), (-360, 672), ('c', -330, 700, -300, 740, -270, 770)]])
tanda(0xE012, 'mk.e', tanda_e)
def tanda_o(g):
    garis(g, [[(-330, -70), (-330, -150), ('c', -330, -205, -270, -210, -240, -170)]])
tanda(0xE013, 'mk.o', tanda_o)
# Tanda mati: titik di kanan huruf, punya lebar sendiri
g = f.createChar(0xE014, 'mk.mati'); titik(g, 80, 270); g.width = 210

# Spasi
for kode, lebar in [(0x20, 330), (0xA0, 330)]:
    g = f.createChar(kode); g.width = lebar

f.selection.all(); f.round(); f.canonicalContours(); f.canonicalStart()
for ext in ('woff2', 'ttf'):
    f.generate(os.path.join(AKAR, 'fonts', 'TamboAlam-Regular.' + ext))
print('font selesai')
