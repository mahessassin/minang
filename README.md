# Alih Aksara Minangkabau

Kode sumber situs **[aksara.terus.in/minang](https://aksara.terus.in/minang/)**: alat gratis untuk menulis aksara Minangkabau versi tabel Tambo Alam.

Aksara ini **belum ada di Unicode** dan **belum lengkap**. Tabel Tambo Alam hanya memuat 15 huruf (a, ba, ta, sa, ga, da, ma, ka, na, wa, ha, pa, la, ra, nga), tanda vokal i, u, e, o, dan tanda mati. Huruf ca, ja, nya, dan ya tidak ada, jadi suku kata itu ditulis Latin dalam kurung siku, misalnya `[ja]`, dan ditampilkan dalam kotak putus-putus. Keaslian aksara ini juga masih diperdebatkan. Penjelasannya ada di bagian Tanya jawab di situs.

- **Alih aksara**: ubah tulisan Latin ke aksara Minangkabau dan sebaliknya. Konsonan akhir diberi tanda mati. Vokal di awal suku kata ditulis dengan huruf a. e dan é sama-sama memakai tanda e.
- **Gambar**: jadikan tulisan aksara gambar untuk media sosial. Ini cara paling aman untuk berbagi, karena teksnya memakai huruf pribadi.
- **Dokumen**: tulis dokumen beraksara Minangkabau, sisipkan gambar, lalu cetak atau simpan PDF.
- **Pepatah**: pepatah dan pantun Minangkabau.

## Font Tambo Alam

Huruf ditaruh di Area Penggunaan Pribadi Unicode (PUA):

| Kode | Huruf | Kode | Huruf | Kode | Tanda |
|---|---|---|---|---|---|
| U+E000 | a | U+E005 | da | U+E00A | ha |
| U+E001 | ba | U+E006 | ma | U+E00B | pa |
| U+E002 | ta | U+E007 | ka | U+E00C | la |
| U+E003 | sa | U+E008 | na | U+E00D | ra |
| U+E004 | ga | U+E009 | wa | U+E00E | nga |

Tanda: U+E010 i, U+E011 u, U+E012 e, U+E013 o (tanpa lebar, menempel pada huruf sebelumnya), U+E014 tanda mati.

Bentuk hurufnya digambar ulang dari tabel Tambo Alam di blog Writing Tradition. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraMinang.alihAksara(teks)`, dan `AksaraMinang.analisis(teks)` untuk uraian per suku kata dengan penanda `kosong`). `index.html` dibangun oleh `_alat/buat-minang.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Tambo Alam**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
