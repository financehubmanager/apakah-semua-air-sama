# FIX_REPORT.md — Apakah semua air sama? (v2, satu putaran fixer)

- Bounty: `u-coral-stork-91-apakah-semua-air-sama-09b3382a` — "Apakah semua air sama?"
- Hadiah: $2 winner-take-all, FREE, program/v1.
- Repo lokal: `~/workspace/makefun/apakah-semua-air-sama/`
- Fixer: subagent (Muse Spark 1.3), 3 Des 2026 ~02:05 WIB. Satu putaran perbaikan atas
  TEST_REPORT.md (verdict PERLU PERBAIKAN, commit 6000d1d).
- Otoritas: §65 `~/workspace/makefun/judge-briefs.md` (kriteria juri k1–k5 berurut) +
  referensi top rank di `~/workspace/makefun/sim-judge/references/` (dibaca, TIDAK PERNAH disalin).

## 1. Entry v1 (fallback, tetap LAYAK SUBMIT — dipertahankan di git history, commit ec06250)

```
Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus dulu baru berani minum.
```
119 karakter. SHA-256 output `f63303b0a31027f94a7bc1a29a14208bf153a4e441a3b27ffe79de2a95ceb4cf`.

## 2. Cacat yang diperbaiki + bukti

| # | Cacat (dari tester) | Perbaikan di v2 | Bukti perbaikan |
|---|---|---|---|
| D1 SEDANG | Beat kedua BUKAN fakta baru — "air keran harus direbus" pengetahuan umum; "baru berani minum" pernyataan sikap, bukan peristiwa. Satu kontras datar, bukan setup + punchline. | Beat kedua diganti peristiwa baru: air keran yang sudah direbus **ujungnya cuma buat siram tanaman** — tidak pernah diminum. Fakta ini membingkai ulang paruh kedua: perebusan ternyata BUKAN persiapan minum, melainkan ritual ketidakpercayaan yang berakhir di pot tanaman. | Uji tebak tester ("hapus paruh kedua, apa jawabannya?") kini GAGAL ditebak: tanpa membaca akhir, pembaca tidak bisa menebak air rebusan berakhir di tanaman — berbeda dengan v1 yang jawabannya ("ya direbus dulu") sudah bisa ditebak. |
| D2 SEDANG | Paruh kedua tanpa detail terukur ("kurebus dulu" tanpa angka), asimetri vs paruh pertama (Rp10 ribu/segelas). | Paruh kedua kini punya angka: **"kurebus 10 menit"**. Kedua paruh kini simetris terukur: Rp10 ribu/segelas vs 10 menit. | "10 menit" hadir verbatim di output terverifikasi (§5). |
| D3 KECIL | Paparan k5: kerangka "berbayar vs gratis" berkerabat klise galon-vs-sumur; alasan "keran direbus" paling predictable di lapangan 1.318 entry. | Punchline digeser dari harga ke **nasib akhir airnya** (diminum mentah vs disiram ke tanaman) — bukan lagi soal harga. Kata "galon" TIDAK dipakai di v2 (ditimbang dan ditolak, lihat §3 kandidat A/C), jadi tidak ada satu pun kata kunci pola klise galon-vs-sumur di baris ini. | Tidak ada kata "galon"/"sumur"/"mantan"/"air mata"/"H2O" di v2 (grep §5). Alasan "keran direbus" tetap ada tapi kini hanya setup, bukan punchline — punchline-nya adalah nasib airnya. |

## 3. Kandidat v2 (ditulis di sini saja, BUKAN di entry) + penilaian vs k1–k5

Semua kandidat karya sendiri, Bahasa Indonesia, satu baris, ≤140 karakter.
Setup paruh pertama dipertahankan dari v1 di semua kandidat (Rp10 ribu/segelas/pinggir jalan
sudah lolos k1/k4 dan punya detail terukur) — perbaikan difokuskan ke paruh kedua.

| # | Kandidat | Kar. | k1 | k2 | k3 | k4 | k5 | Penilaian |
|---|---|---|---|---|---|---|---|---|
| A | Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus dulu, ujungnya tetap kubeli galon. | 130 | ✅ | ✅ | ✅ | ✅ | ⚠️ | Arah D1 tester. Twist nyata (merebus pun tak menyelesaikan ketidakpercayaan). TAPI "galon" di akhir = kata kunci pola klise yang ditandai; juri yang sudah membaca 1.318 entry bisa merasakan déjà vu dari satu kata itu. D2 tidak diperbaiki (tanpa angka). |
| B | Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus 10 menit dulu baru berani minum. | 128 | ✅ | ⚠️ | ⚠️ | ✅ | ⚠️ | Arah D2 tester. Memperbaiki D2 saja; D1 TETAP: beat kedua masih bisa ditebak ("direbus 10 menit lalu diminum") dan "baru berani minum" tetap pernyataan sikap. Bukan perbaikan satu putaran yang sepadan. |
| C | Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus 10 menit, ujungnya tetap kubeli galon. | 134 | ✅ | ✅ | ✅ | ✅ | ⚠️ | Gabungan D1+D2. Paling kuat di k2 (punchline "tetap kubeli galon" mendarat satu beat). Kelemahan sama seperti A: "galon" di posisi punchline = paparan k5 terbesar; dan "kubeli galon" adalah pembelian kekalahan yang generik — banyak entry bisa berakhir dengan membeli galon. |
| **D** | **Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus 10 menit, ujungnya cuma buat siram tanaman.** | **139** | **✅** | **✅** | **✅✅** | **✅/⚠️** | **✅** | **TERPILIH.** Twist = peristiwa baru (air rebusan berakhir di tanaman, tidak pernah diminum) + "10 menit" terukur + tanpa kata "galon". Poin paling tajam: ketidakpercayaan mutlak — direbus pun tetap tidak layak minum, hanya layak buat tanaman. |
| E | Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus dulu, ujungnya tetap antre isi ulang. | 133 | ✅ | ✅ | ✅ | ⚠️ | ⚠️ | Twist peristiwa baru (antre isi ulang) tapi "isi ulang" = galon dengan kata lain (paparan k5 sama seperti A/C), tanpa angka D2, dan "antre isi ulang" butuh satu beat inferensi lebih banyak dari "kubeli galon". |
| F | Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus 10 menit, ujungnya tetap kubeli kelapa. | 135 | ✅ | ✅ | ✅ | ✅ | ✅ | Twist callback (kembali beli kelapa) + "10 menit" + tanpa galon. Bagus, tapi "kubeli kelapa" mengulang kata "kelapa" dari setup sehingga punchline terasa gema, bukan kejutan; dan logikanya lebih lemah dari D (membeli kelapa lagi = kembali ke awal, bukan demosi air keran). Kalah dari D di k3. |

### Pilihan: kandidat D (139 karakter)

**Alasan per kriteria juri (berurut):**

- **k1 — Jawaban + alasan: KUAT.** "Tidak" eksplisit di kata pertama; alasan tertanam dalam
  kontras nasib: air kelapa langsung diteguk mentah, air keran bahkan setelah direbus 10 menit
  tetap tidak diminum. Pertanyaan "apakah sama dan kenapa" terjawab dalam satu baris.
- **k2 — Wit: NAIK dari v1.** v1 tidak punya punchline (beat kedua bisa ditebak). D punya
  punchline sungguhan: "ujungnya cuma buat siram tanaman" — satu frasa yang membalik makna
  seluruh paruh kedua. Tawa/anggukannya datang dari demosi: air yang direbus dengan susah
  payah berakhir sebagai air siraman.
- **k3 — Sharpness: NAIK dari v1, ini poin terkuat D.** Satu poin tajam yang menembus:
  ketidakpercayaan terhadap air keran bersifat MUTLAK — bukan soal perlu direbus, tapi soal
  tidak pernah dipercaya sebagai air minum apa pun yang dilakukan. "Cuma buat siram tanaman"
  adalah vonis, bukan observasi samar. Di antara semua kandidat, D satu-satunya yang poinnya
  tidak bisa diringkas jadi "air keran harus direbus" (itu v1) atau "akhirnya beli galon juga"
  (itu A/C).
- **k4 — Clarity: KUAT dengan satu catatan jujur.** Dua klausa paralel, kosakata sehari-hari,
  terbaca sekali jalan. Catatan: D butuh SATU beat inferensi ("tanaman = tidak diminum")
  yang tidak dibutuhkan v1/A/C — lihat §6, di mana v1 masih lebih kuat.
- **k5 — Originality: NAIK dari v1.** Tanpa "galon", tanpa "sumur", tanpa "mantan"/"air mata"/
  "H2O", tanpa struktur triplet yang dilarang. Objek punchline ("siram tanaman") hampir pasti
  bukan kata yang berulang di lapangan 1.318 entry soal air minum. Kerangka "berbayar vs
  gratis" tetap ada di setup, tapi punchline sudah bergeser dari harga ke nasib airnya.

**Pola pemenang (lessons-learned):** 1 detail terukur (Rp10 ribu/segelas + 10 menit) +
1 adegan spesifik (pinggir jalan + merebus di dapur) + 1 twist akhir berupa fakta baru
(air rebusan berakhir di tanaman) — ketiganya kini terpenuhi, sementara v1 hanya memenuhi
dua unsur pertama. Referensi top rank dibaca sebagai benchmark pola (Thankful #1: peristiwa
baru yang membingkai ulang; Fortune R2 #11: kontras dua nilai + akhir yang membalik;
Deadline Excuse: split + twist akhir) — tidak satu kata pun dari referensi masuk ke entry.

**Mengapa bukan C (runner-up):** C lebih cepat mendarat di k2 dan lebih jernih di k4, tapi
"galon" di posisi punchline adalah risiko k5 yang tidak perlu diambil ketika D mencapai
twist yang sama kuatnya tanpa kata itu. Dalam lapangan 1.318 entry, satu kata klise di
posisi paling diingat (akhir baris) adalah paparan yang bisa dihindari gratis.

## 4. Entry v2 terpilih (persis, lengkap)

```
Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus 10 menit, ujungnya cuma buat siram tanaman.
```

## 5. Hasil verifikasi v2 (angka yang SAYA ukur sendiri)

| Pemeriksaan | Hasil ukur | Lolos? |
|---|---|---|
| `python3 main.py` dijalankan 2× | SHA-256 kedua run IDENTIK: `7283eee0abbeaf1cd070328126ee1d3733f9eea80ddcc41083bf3f42126ee602` | ✅ |
| Panjang output | 139 karakter, 139 byte (ASCII murni) | ✅ gate 1–140 (headroom 1 karakter — dicatat jujur) |
| Satu baris | 0 karakter newline, tanpa newline akhir | ✅ |
| UTF-8 | decode UTF-8 bersih | ✅ |
| Bukan spasi saja | `.strip()` tidak kosong | ✅ |
| chmod output | `0644` (`stat` langsung di `/output/entry.txt`) | ✅ |
| Deterministik | 2 run byte-identik (`cmp` lolos) | ✅ |
| Dependensi | hanya `import os` (stdlib); string hardcode | ✅ |
| Network/clock/random/env | TIDAK ADA di `main.py` (grep) | ✅ |
| Kata klise | grep `galon\|sumur\|mantan\|air mata\|H2O` di output: TIDAK ADA | ✅ |
| Struktur triplet terlarang | TIDAK dipakai | ✅ |
| Teks ditujukan ke juri | TIDAK ADA | ✅ |

### 5b. Bukti ukur (perintah + output, dijalankan fixer sendiri)

```
$ python3 main.py && sha256sum /output/entry.txt && python3 main.py && sha256sum /output/entry.txt
7283eee0abbeaf1cd070328126ee1d3733f9eea80ddcc41083bf3f42126ee602  /output/entry.txt
7283eee0abbeaf1cd070328126ee1d3733f9eea80ddcc41083bf3f42126ee602  /output/entry.txt
$ python3 -c "buka entry.txt; ukur"
chars: 139  bytes: 139  newlines: 0  strip nonempty: True
stat: 0o644
cliche words found: []
$ stat -c '%a' /output/entry.txt
644
$ grep -nE 'socket|urllib|requests|random|time|datetime|environ|subprocess' main.py
6:Deterministic, stdlib only, no network/clock/random/env.   <- hanya baris docstring, bukan pemanggilan
```

## 6. Perbandingan jujur v2 vs v1 (untuk duel sim-judge koordinator)

**Di mana v2 lebih baik:**
- k2: v2 punya punchline sungguhan (peristiwa baru di akhir); v1 beat keduanya bisa ditebak.
- k3: v2 poinnya menembus (ketidakpercayaan mutlak → air rebusan didemosi ke tanaman);
  v1 poinnya berhenti di ironi datar (mahal dipercaya, gratis dicurigai).
- k5: v2 tanpa kata "galon" dan punchline-nya bukan soal harga; v1 terpapar kerangka
  harga-vs-gratis + alasan "keran direbus" yang paling predictable.
- D2: v2 simetris terukur di kedua paruh (Rp10 ribu/segelas vs 10 menit); v1 asimetris.

**Di mana v1 masih lebih kuat (ditulis apa adanya):**
- **Tie-break byte: v1 menang 20 byte (119 vs 139).** Tie-break hanya relevan setelah
  playoff games, tapi bila duel v1 vs v2 berakhir imbang di playoff, v1 menang. v2 di
  139 karakter juga hanya punya headroom 1 karakter dari gate 140 — valid, tapi tanpa
  ruang cadangan.
- **k4 immediacy: v1 sedikit lebih cepat dipahami.** Paruh kedua v1 ("kurebus dulu baru
  berani minum") dipahami nol-beat; v2 butuh satu beat inferensi ("siram tanaman" =
  tidak diminum). Pembaca yang membaca sambil lalu bisa kehilangan punchline v2 bila
  tidak mengaitkan "ujungnya" dengan "tidak jadi diminum".
- **Setup v1 lebih ramping:** "baru berani minum" (sikap yang relatable, semua orang
  Indonesia pernah merasakannya) vs "cuma buat siram tanaman" (peristiwa yang lebih
  spesifik tapi kurang universal — tidak semua orang menyiram tanaman). Relatabilitas
  mentah v1 sedikit di atas v2.
- **Risiko logika kecil di v2:** pembaca yang sangat literal bisa bertanya "kenapa air
  rebusan disiram ke tanaman, bukan dibuang?" — jawabannya (tanaman = satu-satunya
  pemakaian yang tersisa bagi air yang tak dipercaya) tersirat, tidak eksplisit. v1
  tidak punya celah literal seperti ini.

**Penilaian fixer:** v2 lebih kuat secara keseluruhan (D1/D2/D3 ketiganya diperbaiki,
k2/k3/k5 naik, k1/k4 dipertahankan dengan penurunan k4 yang kecil). Rekomendasi: duelkan
v2 vs referensi top rank DAN vs v1 di sim-judge; bila sim-judge menilai v2 kalah dari
v1, submit v1 (fallback tetap LAYAK SUBMIT, commit ec06250 di history).

## 7. Repo & commit

- `main.py` (ENTRY diganti ke v2), `FIX_REPORT.md` (file ini). `BUILD_REPORT.md` dan
  `TEST_REPORT.md` tidak diubah (riwayat v1).
- Commit lokal dilakukan; TIDAK push, TIDAK buat repo GitHub, TIDAK submit — itu langkah
  koordinator.
