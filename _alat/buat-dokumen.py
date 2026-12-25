# Bangun ~/alih-aksara-minang/dokumen/index.html dari halaman Dokumen Kawi
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Minangkabau: Tulis dalam Latin, Jadi Aksara Minang (Tambo Alam), Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Minangkabau versi Tambo Alam langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan tanda vokal dan tanda mati. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#f5e9e1" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#1c1110" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/TamboAlam-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Minang';src:url('../fonts/TamboAlam-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+E000-E01F}\n"
    ".kosong{display:inline-block;font:500 max(.5em,11px)/1.3 var(--sans);letter-spacing:0;color:var(--soft);border:1.5px dashed currentColor;border-radius:5px;padding:.05em .3em;margin:0 .1em;vertical-align:.3em}")
# Palet emas dan krem kertas naskah dari halaman alih aksara Burung
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#f5e9e1,#1c1110);--g1:light-dark(#d9a99b,#6e3a31);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#a3241c,#f08a6a);--aksen-ink:light-dark(#ffffff,#1f0b07);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#fcf7f4,#140d0c);--card:light-dark(#fffcfa,#1f1513);--ink:light-dark(#2a1714,#f3e6e1);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#76605a,#bba49d);--line:light-dark(#efe1da,#3a2925);--hover:light-dark(#f8ebe5,#2b1d1a);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#2a1714,#f8ece6);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#efe4de,#0d0807);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#2a1714').replace('#c98a66', '#c0584a').replace('#d9bba8', '#e2b8ab').replace('#f6ede6', '#f8ebe5').replace('#55443a', '#5c3f38')
# Glif Tambo Alam pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">\uE006</span><h1>Dokumen aksara Minangkabau</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Kata disambung tanpa spasi"')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan huruf"><button type="button" data-h="é" title="é (tanda e)" aria-label="Sisipkan é">é</button></div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>Belum lengkap:</b> ca, ja, nya, ya belum ada hurufnya dan tampil Latin dalam kotak. Konsonan akhir diberi tanda mati. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Pepatah Minang"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', """    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Minangkabau versi tabel Tambo Alam di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Konsonan di akhir suku kata diberi <b>tanda mati</b>: <i>gadang</i> → <span class="aks" data-aks="gadang"></span>.</li>
      <li>Huruf <b>ca, ja, nya, ya</b> belum ada di tabel Tambo Alam, jadi ditulis Latin dalam kotak: <i>jadi</i> → <span class="aks" data-aks="jadi"></span>.</li>
      <li>Vokal di awal suku kata ditulis dengan huruf a: <i>esa</i> → <span class="aks" data-aks="esa"></span>. <b>e</b> dan <b>é</b> sama-sama memakai tanda e.</li>
      <li>f, v, z, dan q ditulis p, b, j, dan k. Angka dan tanda baca tetap seperti aslinya.</li>
      <li>Bawaannya ditulis <b>berspasi</b>. Pilih <b>Tanpa spasi</b> di atas kolom Tulis bila ingin kata disambung.</li>
    </ul>
""")
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', """    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p>Aksara Minangkabau <b>belum ada di Unicode</b>. <b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan huruf pribadi (PUA) yang hanya tampil dengan font <a href="../fonts/TamboAlam-Regular.ttf" download>Tambo Alam</a>. Untuk dikirim ke orang lain, simpan sebagai PDF.</p>
""")
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa (1, 2, 3) karena angka Minangkabau tidak diketahui.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraMinang;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // Baris boleh putus sebelum setiap huruf (tanda vokal dan tanda mati tetap menempel)
  const putus = t => t.replace(/(?<=[^\\s\\[])(?=[\\uE000-\\uE00E])/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)).replace(/\\[([^\\]\\n]*)\\]/g, '<span class=\"kosong\">$1</span>'); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Ranah Minang' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Alam takambang jadi guru.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Minangkabau. Tulis dengan huruf Latin, aksaranya langsung muncul. Huruf yang belum ada tampil dalam kotak.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Aksara ini belum ada di Unicode: di Word, pakai font Tambo Alam.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraMinang;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.innerHTML = A.analisis(el.dataset.aks).map(x => x.kosong ? '<span class=\"kosong\">' + x.l + '</span>' : x.a).join(''); el.lang = 'min';")
rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Minang'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Minangkabau')
s = s.replace('Alih aksara Kawi', 'Alih aksara Minangkabau').replace('aksara Kawi', 'aksara Minangkabau').replace('Aksara Kawi', 'Aksara Minangkabau')
s = s.replace('/kawi/', '/minang/').replace('aksara-kawi', 'aksara-minang').replace('dokumen-kawi', 'dokumen-minang')
s = s.replace('kaw-Kawi', 'min').replace('kaw-Latn', 'min-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "min"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan|Burung|Makas).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import versi; versi.pasang()
