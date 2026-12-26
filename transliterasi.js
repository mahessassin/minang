/*!
 * Alih aksara Minangkabau: mesin alih aksara Latin ⇄ aksara Minangkabau (versi tabel Tambo Alam)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/minang
 */
// Aksara Minangkabau BELUM ada di Unicode. Huruf-hurufnya ditaruh di Area Penggunaan Pribadi (PUA, U+E000–U+E01F)
// dan hanya tampil dengan font Tambo Alam dari situs ini. Teks yang disalin ke tempat lain akan tampil sebagai kotak.
// 15 huruf berbunyi a (a, ba, ta, sa, ga, da, ma, ka, na, wa, ha, pa, la, ra, nga), tanda vokal i, u, e, o, dan tanda mati.
// Huruf ca, ja, nya, dan ya tidak ada di tabel: suku kata itu ditulis Latin dalam kurung siku, misalnya [ca], dan diberi
// tanda kosong supaya halaman bisa menampilkannya dalam kotak putus-putus. Konsonan akhir = huruf + tanda mati.
// e dan é sama-sama memakai tanda e. Angka dan tanda baca tetap seperti aslinya.
(function (root) {
  const KONS = {
    b: '\uE001', t: '\uE002', s: '\uE003', g: '\uE004', d: '\uE005', m: '\uE006', k: '\uE007',
    n: '\uE008', w: '\uE009', h: '\uE00A', p: '\uE00B', l: '\uE00C', r: '\uE00D', ng: '\uE00E'
  };
  const KOSONG = { c: 'c', j: 'j', ny: 'ny', y: 'y' };      // belum ada hurufnya
  const A = '\uE000', MATI = '\uE014';
  const VOKAL = { a: '', i: '\uE010', u: '\uE011', e: '\uE012', o: '\uE013' };
  const NAMA_VOKAL = { i: 'tanda i', u: 'tanda u', e: 'tanda e', o: 'tanda o' };
  const NAMA_KONS = { ng: 'nga', ny: 'nya' };
  const namaKons = x => NAMA_KONS[x] || x + 'a';

  const TOKEN = /ng|ny|[aiueo]|[bcdghjklmnprstwy]|[0-9]+|\[[^\]\n]*\]|[\s\S]/g;
  const isV = x => x in VOKAL;
  const isK = x => x in KONS || x in KOSONG;

  function siapkan(teks) {
    return String(teks).normalize('NFC').toLowerCase()
      .replace(/(?<=^|[\s\p{L}'^])\.e/gu, 'e')
      .replace(/[éèêēëĕə]/g, 'e').replace(/[ôō]/g, 'o').replace(/[āàâ]/g, 'a').replace(/[īìî]/g, 'i').replace(/[ūùû]/g, 'u')
      .replace(/[’‘`]/g, "'")
      .replace(/sy/g, 's').replace(/kh/g, 'k').replace(/gh/g, 'g')
      .replace(/x/g, 'ks').replace(/q/g, 'k').replace(/f/g, 'p').replace(/v/g, 'b').replace(/z/g, 'j');
  }
  const latinRapi = t => t.replace(/(?<=^|[\s\p{L}'^])\.([eE])/gu, (m, b) => b === 'E' ? 'É' : 'é');

  // Memecah teks menjadi suku kata: [{a: aksara, l: bacaan Latin, k: keterangan, kosong: true bila belum ada hurufnya}]
  function analisisInti(teks, { spasi = true } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === '\u00a0' || x === '-'));
    const seg = [];
    let cur = null, butuhVokal = false;
    const baru = (a, l, k, kosong) => { cur = { a, l, k: [k], kosong: !!kosong }; seg.push(cur); };

    for (let i = 0; i < t.length; i++) {
      const x = t[i], lanjut = t[i + 1];

      if (isV(x)) {
        if (butuhVokal) {                                                   // konsonan + vokal
          if (cur.kosong) { cur.l += x; cur.a = '[' + cur.l + ']'; }
          else { cur.a += VOKAL[x]; cur.l += x; if (x !== 'a') cur.k.push(NAMA_VOKAL[x]); }
          butuhVokal = false;
        } else {                                                            // vokal di awal suku kata: huruf a + tanda vokal
          baru(A + VOKAL[x], x, x === 'a' ? 'huruf a' : `huruf a + ${NAMA_VOKAL[x]}`);
        }
        continue;
      }

      if (isK(x)) {
        const kosong = x in KOSONG;
        if (isV(lanjut)) {                                                  // awal suku kata
          if (kosong) baru('[' + x + ']', x, `${namaKons(x)}: belum ada hurufnya, ditulis Latin`, true);
          else baru(KONS[x], x, namaKons(x));
          butuhVokal = true;
          continue;
        }
        // Konsonan akhir atau gugus: huruf + tanda mati
        if (kosong) baru('[' + x + ']', x, `${x}: belum ada hurufnya, ditulis Latin`, true);
        else baru(KONS[x] + MATI, x, `${namaKons(x)} + tanda mati`);
        butuhVokal = false;
        continue;
      }

      // Bukan huruf
      butuhVokal = false;
      if (x === "'") { if (cur) { cur.l += "'"; cur.k.push('tanda petik tidak ditulis'); } continue; }
      if (x[0] === '[') { seg.push({ a: x, l: x.slice(1, -1), k: ['teks Latin apa adanya'], kosong: true }); cur = null; continue; }
      seg.push({ a: x, l: x, k: /^[0-9]+$/.test(x) ? ['angka 0–9 (angka Minangkabau tidak diketahui)'] : [], kosong: false });
      cur = null;
    }
    return seg.map(s => ({ a: s.a, l: s.l, k: s.k.filter(Boolean).join(' + '), kosong: s.kosong }));
  }

  // Tulis sesuai ucapan (pilihan, bawaannya mati): dua vokal yang bertemu disambung bunyi peluncur seperti
  // ucapannya: i/é + vokal disisipi y (setiap → setiyap, siapa → siyapa), u/o + vokal disisipi w
  // (keluarga → keluwarga, doa → dowa). Pilihan diatur dengan aturUcapan(true) atau opsi { ucapan: true }.
  let ucapanAktif = false;
  const aturUcapan = v => (ucapanAktif = !!v);
  function sesuaiUcapan(teks) {
    return String(teks).normalize('NFC')
      // Aksara Minangkabau belum punya huruf ya, jadi hanya peluncur w yang disisipkan
      .replace(/([uūUŪ])(?=[aeioéèêĕāīōAEIOÉÈÊĔ])/gu, '$1w')
      .replace(/([oōOŌ])(?=[aeéèAEÉÈ])/gu, '$1w');
  }
  function analisis(teks, opsi = {}) {
    const ucapan = opsi && typeof opsi.ucapan === 'boolean' ? opsi.ucapan : ucapanAktif;
    return analisisInti(ucapan ? sesuaiUcapan(teks) : teks, opsi);
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara Minangkabau → Latin. Bagian dalam kurung siku dikembalikan apa adanya.
  const BALIK_K = Object.fromEntries(Object.entries(KONS).map(([l, a]) => [a, l]));
  const BALIK_V = Object.fromEntries(Object.entries(VOKAL).filter(([, a]) => a).map(([l, a]) => [a, l]));
  function balik(teks) {
    let out = '', suku = null, dalam = false;
    const tutup = () => { if (suku) { out += suku.c + suku.v; suku = null; } };
    for (const c of String(teks).normalize('NFC')) {
      if (dalam) { if (c === ']') dalam = false; else out += c; continue; }
      if (c === '[') { tutup(); dalam = true; }
      else if (c in BALIK_K) { tutup(); suku = { c: BALIK_K[c], v: 'a' }; }
      else if (c === A) { tutup(); suku = { c: '', v: 'a' }; }
      else if (c in BALIK_V && suku) suku.v = BALIK_V[c];
      else if (c === MATI && suku) suku.v = '';
      else { tutup(); out += c; }
    }
    tutup();
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Minangkabau',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/minang',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraMinang = { aturUcapan, sesuaiUcapan, get ucapan() { return ucapanAktif; }, alihAksara, analisis, balik, siapkan, latinRapi, KONS, KOSONG, VOKAL, A, MATI, NAMA_VOKAL, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraMinang;
})(typeof window !== 'undefined' ? window : globalThis);
