# Bangun ~/alih-aksara-minang/index.html dari halaman Jawa (pola yang sama dengan buat-burung.py di repo Burung)
import json, re, subprocess, html, os

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)   # buang penanda versi halaman Jawa (versi.py menambahkan milik sendiri)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def node(js):
    return json.loads(subprocess.check_output(['node', '-e', 'const M=require(%s);' % json.dumps(MESIN) + js]))

def minang(*teks, spasi=True):
    return node('console.log(JSON.stringify(%s.map(t=>M.alihAksara(t,{spasi:%s}))))' % (json.dumps(list(teks)), 'true' if spasi else 'false'))

def mhtml(t):
    """Aksara sebagai HTML: suku kata yang belum ada hurufnya tampil Latin dalam kotak putus-putus."""
    seg = node('console.log(JSON.stringify(M.analisis(%s).map(s=>[s.a,s.l,s.kosong])))' % json.dumps(t))
    return ''.join(f'<span class="kosong">{html.escape(l)}</span>' if k else html.escape(a) for a, l, k in seg)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

(JUDUL, TERIMA, UNGKAPAN_A, HURUF_A, TANDA_A, KOSONG_A, TANYA_A, GAMBAR_A, SALAM) = minang(
    'Minangkabau', 'Tarimo kasih', 'Pepatah', 'Huruf', 'Tanda', 'Kosong', 'Soal', 'Gambar', 'Salamaik datang')
C_GADANG, C_RUMAH, C_ALAM, C_ESA, C_SAMBAH = minang('gadang', 'rumah', 'alam', 'esa', 'sambah')
H_JADI, H_CANCANG = mhtml('jadi'), mhtml('cancang')
KA = '\uE007'
LANG = 'min'

# ---------------- Kepala dokumen ----------------
DESK = 'Tulis aksara Minangkabau (versi tabel Tambo Alam) dari huruf Latin, lengkap dengan tanda vokal, tanda mati, dan uraian tiap suku kata. Aksaranya belum ada di Unicode dan belum lengkap. Bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
assert DESK_LAMA in s
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Minangkabau · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Minangkabau Online: Latin ke Aksara Minang (Tambo Alam) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Minangkabau: Latin ⇄ aksara Minang versi Tambo Alam')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/minang')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/minang'")
s = s.replace('aksara-jawa.png', 'aksara-minang.png')
rep('content="#efe5d6" media', 'content="#f5e9e1" media')
rep('content="#1e1712" media', 'content="#1c1110" media')
rep(f'content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Minangkabau: tulisan aksara Minang pada lembar naskah dan atap gonjong rumah gadang"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/TamboAlam-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Minangkabau versi tabel Tambo Alam (15 huruf, tanda vokal i, u, e, o, dan tanda mati) dan sebaliknya. Aksara ini belum ada di Unicode, jadi ditampilkan dengan font Tambo Alam di Area Penggunaan Pribadi; suku kata ca, ja, nya, ya yang belum ada hurufnya ditulis Latin dalam kotak. Ada uraian tiap suku kata, editor gambar, pepatah Minang, dan penjelasan tentang keraguan atas keaslian aksara ini. Tampilannya merah, hitam, dan emas dengan atap gonjong rumah gadang.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Minang';src:url('fonts/TamboAlam-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;unicode-range:U+E000-E01F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Minang'")
s = s.replace('"Aksara Jawa"', '"Aksara Minang"')

# Palet merah, hitam, dan emas (marawa dan songket Minangkabau)
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#f5e9e1,#1c1110);--g1:light-dark(#d9a99b,#6e3a31);--g2:light-dark(#e4bfb3,#592f28);--g3:light-dark(#eed4cb,#45251f);--g4:light-dark(#f3e1da,#301b17);\n'
       ' --aksen:light-dark(#a3241c,#f08a6a);\n'
       ' --lempeng-garis:light-dark(#2a1714,#f3e2d9);--lempeng-isi:light-dark(#f6e3c8,#3a2a22);--kilau:light-dark(#ffffff,#f7e6d6);--bulan:light-dark(#fbf3ef,#241614);--aksen-ink:light-dark(#ffffff,#1f0b07);\n'
       ' --kayu:light-dark(#b38630,#d9b25e);--tali:light-dark(#a3241c,#f08a6a);\n'
       ' --bg:light-dark(#fcf7f4,#140d0c);--card:light-dark(#fffcfa,#1f1513);--ink:light-dark(#2a1714,#f3e6e1);\n'
       ' --soft:light-dark(#76605a,#bba49d);--line:light-dark(#efe1da,#3a2925);--hover:light-dark(#f8ebe5,#2b1d1a);\n'
       ' --aks:light-dark(#2a1714,#f8ece6);')
for a, b in [('#3a2717', '#2a1714'), ('%233a2717', '%232a1714'), ('#8b5a2b', '#a3241c'), ('#e0b787', '#f08a6a'),
             ('#6e4520', '#2a1714'), ('#f8f1e6', '#fbf3ef')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "songket: ['#f4dca6', '#c9983c']")
rep("sogan: ['#5a3518', '#26140a']", "marawa: ['#7a1a14', '#200605']")
s = s.replace("['#a3241c', 'soga']", "['#a3241c', 'merah']").replace("['#2a1714', 'cokelat sogan']", "['#2a1714', 'hitam']")

# ---------------- Hero: lembar naskah dan rumah gadang ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 420px}\n'
    '.lempeng-svg text{font-family:\'Aksara Minang\',serif;fill:var(--lempeng-garis)}\n'
    '.gonjong .atap{fill:var(--aksen)}.gonjong .badan{fill:var(--lempeng-isi);stroke:var(--lempeng-garis);stroke-width:2.4;stroke-linejoin:round}\n'
    '.gonjong .tiang{stroke:var(--lempeng-garis);stroke-width:2.4;stroke-linecap:round}.gonjong .ukir{fill:none;stroke:var(--kayu);stroke-width:1.6}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(96px,10vw,124px);height:calc(100% - clamp(220px,21vw,250px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:56px;right:-24px;height:190px;width:auto;max-width:none}')

# Tulisan pada lembar naskah (tanpa suku kata ca/ja/nya/ya supaya semuanya beraksara)
BARIS = minang('Bismillah', 'Mahesa Muhammad Elba', 'Alam takambang', 'Minangkabau')
UKURAN = (40, 28, 36, 40)
TEKS = ''.join(f'<text x="262" y="{y}" text-anchor="middle" font-size="{u}">{t}</text>' for t, y, u in zip(BARIS, (340, 404, 468, 532), UKURAN))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".7"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="410" r="232" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <path d="M-40,250 C40,236 90,262 160,250 S280,236 340,250"/>
      <path d="M300,640 C360,626 410,654 470,640 S560,628 600,638"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Lembar naskah. Tulisan: "Bismillah", nama pembuat "Mahesa Muhammad Elba",
           "Alam takambang" (dari pepatah "alam takambang jadi guru"), dan "Minangkabau". -->
      <g id="lempeng" role="presentation">
        <path d="M126,272 C204,262 322,280 398,270 L406,590 C326,600 204,582 118,592 Z" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.6" stroke-linejoin="round"/>
        <path d="M150,294 C220,286 316,300 378,292 M146,566 C220,558 316,572 382,566" fill="none" stroke="var(--kayu)" stroke-width="1" opacity=".5"/>
        {TEKS}
        <rect x="118" y="262" width="290" height="340" fill="url(#kilau)" opacity=".9"/>
      </g>
    </g>
    <g class="lapis" data-d="1.5">
      <!-- Rumah gadang dengan empat gonjong (atap runcing seperti tanduk kerbau) -->
      <g class="gonjong">
        <path class="atap" d="M152,204 C142,182 128,150 100,118 C134,140 162,158 200,166 C210,150 214,126 204,94 C226,128 244,150 262,154 C280,150 298,128 320,94 C310,126 314,150 324,166 C362,158 390,140 424,118 C396,150 382,182 372,204 Z"/>
        <path class="badan" d="M164,200 L360,200 L356,250 L168,250 Z"/>
        <path class="ukir" d="M178,214 L346,214 M178,234 L346,234 M186,214 L194,234 L202,214 L210,234 L218,214 L226,234 L234,214 L242,234 L250,214 L258,234 L266,214 L274,234 L282,214 L290,234 L298,214 L306,234 L314,214 L322,234 L330,214 L338,234"/>
        <path class="tiang" d="M180,250 L180,266 M222,250 L222,266 M262,250 L262,266 M302,250 L302,266 M344,250 L344,266"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: lembar naskah memiring dan berkilau mengikuti tetikus, rumah gadang, kabut, dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik naskah: kilau menyapu lembarnya")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 480;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Minangkabau';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../jawi/" title="Alih aksara Jawi">Aksara Jawi</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{minang("ma")[0]}</span>Alih aksara Minangkabau</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#pepatah">Pepatah</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Salamaik datang</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Minangkabau</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#pepatah">Pepatah</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../jawi/">Aksara Jawi</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Ketik dalam huruf Latin, aksara Minangkabau versi tabel Tambo Alam langsung muncul. Aksara ini <a href="#belum-lengkap">belum ada di Unicode dan hurufnya belum lengkap</a>: ca, ja, nya, dan ya ditulis Latin dalam kotak.</p>')
seg = node('console.log(JSON.stringify(M.analisis("Minangkabau").map(s=>[s.a,s.l])))')
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Minangkabau di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Salamaik datang di ranah Minang.
Alam takambang jadi guru.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Pepatah acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Minangkabau yang disalin dari situs ini. Bagian dalam kurung siku, misalnya [ja], dikembalikan apa adanya.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Konsonan di akhir suku kata diberi <b>tanda mati</b> (titik di kanan): <b>gadang</b> → <span class="aks">{C_GADANG}</span>. '
       f'Huruf <b>ca, ja, nya, ya</b> tidak ada di tabel Tambo Alam, jadi ditulis Latin dalam kotak: <b>jadi</b> → <span class="aks">{H_JADI}</span>. '
       f'<b>e</b> dan <b>é</b> sama-sama memakai tanda e. Vokal di awal suku kata ditulis dengan huruf a: <b>esa</b> → <span class="aks">{C_ESA}</span>. '
       f'f, v, z, dan q ditulis p, b, j, dan k. Angka dan tanda baca tetap seperti aslinya.</p>')
rep(f'<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Minangkabau</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Minangkabau di aplikasi lain?</b> Aksara ini belum ada di Unicode, jadi teks yang disalin hanya terbaca di perangkat yang memasang font Tambo Alam. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/TamboAlam-Regular.ttf" download>Unduh font</a>')
rep('title="Tulisan baku: kata disambung tanpa spasi, konsonan akhir kata disambung pasangan"', 'title="Kata disambung tanpa spasi"')
rep('title="Kata dipisah spasi agar mudah dibaca, konsonan akhir kata diberi pangkon"', 'title="Kata dipisah spasi"')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Minang',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus{display:none}\n')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, KONS, VOKAL, A, MATI, NAMA_VOKAL } = window.AksaraMinang;")
s = s.replace("'aksj-'", "'aksmn-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Minangkabau')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Minangkabau';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Minangkabau' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    f"    hasil.lang = '{LANG}';\n    latin.lang = '{LANG}';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Minangkabau', 'Padang', 'Bukittinggi', 'rumah gadang', 'randang', 'marantau', 'Pagaruyung', 'Sumatera Barat'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(ambil('spasi') !== 'tidak');")
# Suku kata tanpa huruf: tampil Latin dalam kotak putus-putus
rep("el.className = 'suku'; el.textContent = sg.a;", "el.className = sg.kosong ? 'suku kosong' : 'suku'; el.textContent = sg.kosong ? sg.l : sg.a;")
# Salin dari mesin, supaya bagian tanpa huruf tetap bertanda kurung siku
rep("await navigator.clipboard.writeText(hasil.textContent);", "await navigator.clipboard.writeText(arah === 'maju' ? alihAksara(latin.value, { spasi }) : hasil.textContent);")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const DASAR = ['b', 't', 's', 'g', 'd', 'm', 'k', 'n', 'w', 'h', 'p', 'l', 'r', 'ng'];
  $('g-wyanjana').innerHTML = tile(A, 'a', 'huruf vokal') + DASAR.map(l => tile(KONS[l], l + 'a')).join('');
  $('g-sandhangan').innerHTML = ['i', 'u', 'e', 'o'].map(v => tile(KONS.k + VOKAL[v], 'k' + v, NAMA_VOKAL[v].replace(/^tanda /, ''))).join('')
    + tile(KONS.k + MATI, 'k', 'tanda mati', 'ak');
  $('g-ngimbang').innerHTML = ['ca', 'ja', 'nya', 'ya'].map(l => tile(`<span class="kosong">${l}</span>`, l, 'belum ada')).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Aksara ini belum ada di Unicode: pasang font Tambo Alam, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Pepatah Minang (pengganti paribasan) ----------------
PEPATAH = [
    {'l': 'Alam takambang jadi guru',
     'a': 'Alam yang terbentang dijadikan guru: belajarlah dari apa yang terjadi di sekitar.', 's': 'Pepatah Minangkabau'},
    {'l': 'Adat basandi syarak, syarak basandi Kitabullah',
     'a': 'Adat bersendikan syariat, syariat bersendikan Kitab Allah.', 's': 'Falsafah adat Minangkabau'},
    {'l': 'Bulek aia dek pambuluah, bulek kato dek mufakat',
     'a': 'Air bulat karena pembuluh, kata bulat karena mufakat.', 's': 'Pepatah Minangkabau'},
    {'l': 'Di ma bumi dipijak, di sinan langik dijunjuang',
     'a': 'Di mana bumi dipijak, di situ langit dijunjung: hormati adat tempat kita berada.', 's': 'Pepatah Minangkabau'},
    {'l': 'Karatau madang di hulu, babuah babungo balun; marantau bujang dahulu, di rumah paguno balun',
     'a': 'Merantaulah dahulu, karena di kampung belum banyak gunanya.', 's': 'Pantun Minangkabau'},
]
for k in PEPATAH:
    k['x'] = mhtml(k['l'])
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{k['x']}</p><p class="l" lang="min">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(PEPATAH))
PEPATAH_HTML = f'''<section class="kt" id="pepatah"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{UNGKAPAN_A}</span> Kato pusako</p>
    <h2>Pepatah dan pantun Minangkabau</h2>
    <p class="isi">Petuah adat yang diwariskan turun-temurun, ditulis dengan aksara versi Tambo Alam. Suku kata yang belum ada hurufnya tampil dalam kotak. Klik <b>Tulis di alat</b> untuk melihat uraian tiap suku katanya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', PEPATAH_HTML)

PEPATAH_CSS = '''
/* Pepatah */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.8;color:var(--aks);margin:0}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}

/* Suku kata yang belum ada hurufnya: Latin dalam kotak putus-putus */
.kosong{display:inline-block;font:500 max(.5em,12px)/1.3 var(--sans);letter-spacing:0;color:var(--soft);border:1.5px dashed currentColor;border-radius:6px;padding:.1em .35em;margin:0 .12em;vertical-align:.35em}
.suku.kosong:hover,.suku.kosong.aktif{color:var(--aksen)}
.tile .kosong{font-size:16px;vertical-align:middle}
.peringatan{border:1.5px dashed var(--aksen);border-radius:14px;padding:12px 16px;margin:0 0 18px;font-size:15px;color:var(--ink);background:var(--card)}
.peringatan b{color:var(--aksen)}
.lead a,.peringatan a{color:var(--aksen)}
'''
rep('/* Arah & uraian */', PEPATAH_CSS + '\n/* Arah & uraian */')

PEPATAH_JS = '''<script>
{
  // Pepatah Minang: tulis ke alat atau jadikan gambar
  const { analisis } = window.AksaraMinang;
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const esc = t => t.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
  const isi = u => {
    const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click();
    l.value = u.l; l.dispatchEvent(new Event('input', { bubbles: true }));
  };
  const segarkan = () => {
    const spasi = $('m-spasi').getAttribute('aria-pressed') === 'true';
    document.querySelectorAll('.kutip').forEach(f => {
      f.querySelector('.aks').innerHTML = analisis(DATA[f.dataset.i].l, { spasi }).map(s => s.kosong ? `<span class="kosong">${esc(s.l)}</span>` : esc(s.a)).join('');
    });
  };
  ['m-spasi', 'm-rapat'].forEach(id => $(id).addEventListener('click', segarkan));
  segarkan();
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const u = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(u); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(u.l, { pasangan: true, spasi: $('m-spasi').getAttribute('aria-pressed') === 'true' }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Pepatah acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([{'l': k['l']} for k in PEPATAH], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', PEPATAH_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf dan tanda aksara Minangkabau</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
  </div>
  <p class="peringatan"><b>Belum lengkap.</b> Ini huruf versi tabel Tambo Alam yang beredar luas. Tabel itu tidak memuat ca, ja, nya, ya, maupun angka, dan keaslian aksaranya masih diperdebatkan. <a href="#belum-lengkap">Baca penjelasannya</a>.</p>
  <h3>Huruf <span class="aks" aria-hidden="true">{HURUF_A}</span><small>15 huruf yang berbunyi a; vokal di awal suku kata memakai huruf a</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Tanda <span class="aks" aria-hidden="true">{TANDA_A}</span><small>tanda vokal i, u, e, o, dan tanda mati untuk konsonan akhir</small></h3>
  <div class="grid" id="g-sandhangan"></div>
  <h3>Belum ada hurufnya <span class="aks" aria-hidden="true">{KOSONG_A}</span><small>ditulis Latin dalam kotak sampai ditemukan sumber yang lebih lengkap</small></h3>
  <div class="grid" id="g-ngimbang"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: <a href="https://writingtradition.blogspot.com/2018/03/menelisik-aksara-minangkabau.html">Menelisik aksara Minangkabau</a> (Writing Tradition), '
               '<a href="https://amira.co.id/keraguan-terhadap-dua-aksara-minangkabau">Keraguan terhadap dua aksara Minangkabau</a> (Amira), '
               '<a href="https://radiobuku.com/aksara-minang-tidak-diketahui/">Aksara Minang tidak diketahui</a> (Radio Buku), dan '
               '<a href="http://repository.upiyptk.ac.id/14589/">Repositori UPI YPTK</a>.')
FAQ = [
    ('Apa itu aksara Minangkabau?',
     'Yang disebut aksara Minangkabau di sini adalah aksara dari tabel Tambo Alam. Menurut keterangan yang beredar, aksara ini berasal dari kitab Tambo Alam milik Datuk Suri Dirajo dan Datuk Bandaro Kayo di Pariangan, Padang Panjang, dan pernah diperkenalkan dalam seminar sejarah dan kebudayaan Minangkabau di Batusangkar tahun 1970. Bentuknya abugida: setiap huruf berbunyi a, bunyinya diubah dengan tanda vokal, dan titik di kanan huruf mematikan bunyi a. Ada 15 huruf: a, ba, ta, sa, ga, da, ma, ka, na, wa, ha, pa, la, ra, dan nga.',
     'Yang disebut aksara Minangkabau di sini adalah aksara dari <b>tabel Tambo Alam</b>. Menurut keterangan yang beredar, aksara ini berasal dari kitab Tambo Alam milik Datuk Suri Dirajo dan Datuk Bandaro Kayo di Pariangan, Padang Panjang, dan pernah diperkenalkan dalam seminar sejarah dan kebudayaan Minangkabau di Batusangkar tahun 1970. Bentuknya abugida: setiap huruf berbunyi a, bunyinya diubah dengan tanda vokal, dan titik di kanan huruf mematikan bunyi a. Ada 15 huruf: a, ba, ta, sa, ga, da, ma, ka, na, wa, ha, pa, la, ra, dan nga.'),
    ('Kenapa aksaranya belum lengkap?',
     'Tabel Tambo Alam tidak memuat huruf ca, ja, nya, dan ya, padahal bahasa Minang memakai bunyi-bunyi itu, misalnya dalam kata jadi dan cancang. Angka juga tidak ada. Di situs ini suku kata tersebut ditulis Latin dalam kotak bergaris putus-putus supaya tetap bisa dibaca. Bila nanti ada sumber yang lebih lengkap dan terpercaya, hurufnya akan ditambahkan.',
     f'Tabel Tambo Alam tidak memuat huruf <b>ca, ja, nya,</b> dan <b>ya</b>, padahal bahasa Minang memakai bunyi-bunyi itu, misalnya <i>jadi</i> {A_(H_JADI)} dan <i>cancang</i> {A_(H_CANCANG)}. Angka juga tidak ada. Di situs ini suku kata tersebut ditulis Latin dalam kotak bergaris putus-putus supaya tetap bisa dibaca. Bila nanti ada sumber yang lebih lengkap dan terpercaya, hurufnya akan ditambahkan.'),
    ('Apakah aksara ini benar-benar asli Minangkabau?',
     'Masih diperdebatkan. Kitab tambo yang disebut memuat aksara ini belum pernah ditunjukkan kepada umum. Uli Kozok, peneliti aksara-aksara Sumatra, meragukannya karena ciri-cirinya berbeda dari aksara Sumatra lain. Herwandi dari Universitas Andalas menyebut tidak ada naskah beraksara Minangkabau asli yang bisa dijadikan pembanding; naskah-naskah Minangkabau yang dikenal ditulis dengan huruf Arab dan Jawi (Arab-Melayu). Situs ini menyediakan aksara Tambo Alam karena banyak orang ingin menuliskannya, bukan untuk memastikan keasliannya. Ada juga aksara yang disebut aksara Tambo Ruweh Buku dari Sulit Air; aksara itu tidak dipakai di sini.',
     'Masih diperdebatkan. Kitab tambo yang disebut memuat aksara ini belum pernah ditunjukkan kepada umum. Uli Kozok, peneliti aksara-aksara Sumatra, meragukannya karena ciri-cirinya berbeda dari aksara Sumatra lain. Herwandi dari Universitas Andalas menyebut tidak ada naskah beraksara Minangkabau asli yang bisa dijadikan pembanding; naskah-naskah Minangkabau yang dikenal ditulis dengan huruf Arab dan <a href="../jawi/">Jawi</a> (Arab-Melayu). Situs ini menyediakan aksara Tambo Alam karena banyak orang ingin menuliskannya, bukan untuk memastikan keasliannya. Ada juga aksara yang disebut aksara Tambo Ruweh Buku dari Sulit Air; aksara itu tidak dipakai di sini.<br><small>' + SUMBER_HTML + '</small>'),
    ('Kenapa teks yang disalin tampil kotak-kotak?',
     'Aksara Minangkabau belum ada di Unicode, standar huruf komputer. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font Tambo Alam buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak atau huruf acak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar. Fontnya bisa diunduh gratis dengan lisensi SIL Open Font License 1.1.',
     'Aksara Minangkabau belum ada di <b>Unicode</b>, standar huruf komputer. Hurufnya ditaruh di Area Penggunaan Pribadi (<i>Private Use Area</i>) dan hanya tampil dengan font <b>Tambo Alam</b> buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak atau huruf acak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>. Fontnya bisa <a href="fonts/TamboAlam-Regular.ttf" download>diunduh gratis</a> dengan lisensi SIL Open Font License 1.1.'),
    ('Bagaimana aturan menulisnya di alat ini?',
     'Konsonan di akhir suku kata diberi tanda mati, misalnya gadang dan sambah. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal, misalnya esa. Huruf a dan huruf ha berbeda: rumah ditulis dengan ha bertanda mati. e dan é sama-sama memakai tanda e. Bunyi serapan disesuaikan: f menjadi p, v menjadi b, z menjadi ja, q menjadi ka, sy menjadi sa, dan kh menjadi ka. Angka dan tanda baca tetap seperti aslinya.',
     f'Konsonan di akhir suku kata diberi <b>tanda mati</b>: <i>gadang</i> {A_(C_GADANG)}, <i>sambah</i> {A_(C_SAMBAH)}. Vokal di awal suku kata ditulis dengan huruf a ditambah tanda vokal: <i>esa</i> {A_(C_ESA)}. Huruf a dan huruf ha berbeda: <i>rumah</i> {A_(C_RUMAH)}. <b>e</b> dan <b>é</b> sama-sama memakai tanda e. Bunyi serapan disesuaikan: f menjadi p, v menjadi b, z menjadi ja, q menjadi ka, sy menjadi sa, dan kh menjadi ka. Angka dan tanda baca tetap seperti aslinya.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Bentuk huruf digambar ulang oleh Mahesa Muhammad Elba dengan mencontoh tabel Tambo Alam yang dimuat blog Writing Tradition, lalu dijadikan font Tambo Alam. Belum ada font aksara Minangkabau berlisensi terbuka yang masih bisa diunduh. Bentuk aslinya di naskah mungkin berbeda.',
     'Bentuk huruf digambar ulang oleh Mahesa Muhammad Elba dengan mencontoh tabel Tambo Alam yang dimuat blog <a href="https://writingtradition.blogspot.com/2018/03/menelisik-aksara-minangkabau.html">Writing Tradition</a>, lalu dijadikan font Tambo Alam. Belum ada font aksara Minangkabau berlisensi terbuka yang masih bisa diunduh. Bentuk aslinya di naskah mungkin berbeda.'),
    ('Apakah alih aksara Minangkabau ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Minangkabau ini?'
PEMBUAT_TEKS = 'Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, dan Jawi, serta font Sunda Pasangan dan Tambo Alam.'

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-lengkap"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, dan <a href="../jawi/">Jawi</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Minangkabau</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
# Tautan #belum-lengkap membuka jawabannya
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-lengkap') document.getElementById('belum-lengkap').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-lengkap"]')) document.getElementById('belum-lengkap').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node_ in ld['@graph']:
    if node_['@type'] == 'Person':
        node_['url'] = 'https://aksara.terus.in/minang/'; node_['image'] = 'https://aksara.terus.in/minang/ikon/mahesa.jpg'
    if node_['@type'] == 'WebApplication':
        node_['@id'] = 'https://aksara.terus.in/minang/#aplikasi'; node_['name'] = 'Alih Aksara Minangkabau'
        node_['url'] = 'https://aksara.terus.in/minang/'; node_['description'] = DESK; node_['image'] = 'https://aksara.terus.in/minang/og.png'
        node_['featureList'] = ['Alih aksara Latin ke aksara Minangkabau (versi Tambo Alam)', 'Alih aksara aksara Minangkabau ke Latin',
                                'Tanda mati otomatis', 'Uraian tiap suku kata', 'Editor gambar aksara Minangkabau', 'Pepatah Minangkabau', 'Font Tambo Alam']
    if node_['@type'] == 'FAQPage':
        node_['@id'] = 'https://aksara.terus.in/minang/#tanya'
        node_['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Tarimo kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Minangkabau di halaman ini ditampilkan dengan font <a href="fonts/TamboAlam-Regular.ttf" download>Tambo Alam</a> (SIL Open Font License 1.1), digambar ulang dari tabel Tambo Alam. Aksara ini belum ada di Unicode.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../rejang/">Rejang</a>, <a href="../lontara/">Lontara</a>, <a href="../burung/">Burung</a>, <a href="../jawi/">Jawi</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Tambo Alam © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Minangkabau%20(Tambo%20Alam)')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fminang%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraMinang')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Aksara Minangkabau belum ada di Unicode, jadi teks yang disalin ke WhatsApp atau Instagram pasti tampil kotak-kotak.')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraMinang.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Minangkabau', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Ranah Minang',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Bulek kato\\ndek mufakat', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '\\uE000\\uE001\\uE002\\uE003\\uE004\\uE005\\uE006\\uE007\\uE008\\uE009\\uE00A\\uE00B\\uE00C\\uE00D\\uE00E';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Minangkabau di aksara.terus.in/minang';")
rep("document.fonts.load('400 100px \"Aksara Minang\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Minang\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Minang\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Minang\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Minangkabau').replace('alih aksara Jawa ini', 'alih aksara Minangkabau ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/minang')
s = s.replace('aksara Jawa', 'aksara Minangkabau').replace('Aksara Jawa', 'Aksara Minangkabau')
s = s.replace('aksara <a href="../jawa/">Minangkabau</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: tanda vokal dan tanda mati menempel pada huruf sebelumnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /(?!)/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian pepatah */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
# Di layar sempit keterangan judul tabel turun ke baris sendiri
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')

s = motif.pasang(s, 'minang', '#2a1714')
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
print('selesai', len(s))

import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import versi; versi.pasang()
