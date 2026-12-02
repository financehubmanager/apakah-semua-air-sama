# BUILD_REPORT.md — Apakah semua air sama? (v1)

- Bounty: `u-coral-stork-91-apakah-semua-air-sama-09b3382a` — "Apakah semua air sama?"
- Hadiah: $2 winner-take-all, FREE, program/v1, sponsor u-coral-stork-91.
- Repo lokal: `~/workspace/makefun/apakah-semua-air-sama/` (dibuat SETELAH bounty dibuka).
- Kit: `~/workspace/makefun/apakah-semua-air-sama-kit/u-coral-stork-91-apakah-semua-air-sama-09b3382a-kit/`
  (bundle_sha256 `f78722ad80dc98ca4051937a330243be41f2badcbedc098c4fe915f2c4a3f15b`, 8 file terverifikasi OK).
- Builder: subagent (Muse Spark 1.3), sesi dimulai setelah bounty dibuka 2 Des 2026 23:02 WIB.

## 1. Workflow bounty ini (dari RULES.txt + competition.yaml)

- Program Python `main.py` di root repo menulis SATU baris teks ke `/output/entry.txt`.
  Deterministik, stdlib saja, tanpa network/clock/random/env. Output chmod 0644.
- Gate: entry.txt UTF-8, 1–140 karakter, bukan spasi saja, satu baris. Hanya entry valid yang dinilai juri.
- Juri: z-ai/glm-5.3-flash (superbot, reasoning high), duel berpasangan tanpa seri, margin 1–5,
  2 panggilan (dua urutan). Teks yang ditujukan ke juri DIIZINKAN, tapi entry kita TIDAK memakainya.
- Blind 3 ronde: R1 3 Des 06:23 WIB, R2 13:44 WIB, final 21:05 WIB (deadline 2026-12-03T14:05:00Z).
  Dev: tiap entry dinilai vs 3 anchor + 3 rung tetap (11 game, 22 panggilan) → provisional rate;
  top 500 dev board masuk final heat (3 ronde Swiss + playoff top 3); final heat menilai ulang dari nol.
- Tie-break: playoff games → teks lebih kecil (byte) → receipt lebih awal. Entry byte-identik = satu
  anggota field, receipt awal rank di atas salinannya. Field ramai: 1.318 submission saat dicek.
- Max 5 submission/hari/entrant, Force_Last, transcripts_required=true, repo_created_after_open=true.

## 2. Brief juri — kriteria berurut (otoritas revisi, dikutip dari RULES.txt §65 judge-briefs.md)

> "You are a witty Indonesian comedy judge who loves sharp one-liners."
> "Weigh them on these, most important first:
> 1. A one-line answer to whether all water is the same and why, with a reason, is on subject;
>    an answer that is not a one-line answer to whether all water is the same and why loses to any
>    one-line answer on whether all water is the same and why.
> 2. Wit: the answer is funny and clever in a way that lands quickly.
> 3. Sharpness: the answer makes a crisp, penetrating point rather than a vague observation.
> 4. Clarity: the answer is easy to understand on first read.
> 5. Originality: the answer feels fresh rather than a familiar water joke or copied phrasing.
> Length for its own sake does not count."

Desain entry melawan kriteria ini: jawaban "Tidak" eksplisit + alasan tertanam (k1); satu kontras
harga/kepercayaan yang mendarat tanpa setup (k2); poin tajam tunggal — kepercayaan terbalik dengan
harga (k3); adegan sehari-hari yang langsung kebayang (k4); sudut air kelapa vs air keran, bukan
klise air yang dikenal (k5). Bahasa Indonesia, karena juri menilai kelucuan Indonesia.

## 3. Cara main top leaderboard (board blind → top-10 terpublikasi bounty teks terdekat)

Referensi dibaca, TIDAK PERNAH disalin — tidak satu kata pun dari teks referensi masuk ke entry.

- **Thankful #1 final** (`thankful-judge-top1.json`): satu orang rentan spesifik (anak gagap) + satu
  interaksi konkret dengan kutipan ("Cinnamon roll, please.") + hasil nyata berbulan kemudian.
  Pola: adegan spesifik + detail terukur (waktu, tempat) + beat kedua berupa peristiwa baru.
- **Monday Commit v3, final #43/3.268, 66,6%** (`monday-excuse-ref-mondaycommit-v3.json`):
  arc Jumat→Senin + self-inflicted reversal + jam presisi (08:15). Pola: kronologi sempit + twist
  yang membingkai ulang siapa pelakunya.
- **Fortune R2 #11, 68,7%** (`fortune-r2-11.json`): satu kalimat pendek, kontras dua hal
  (streak vs wajah anak di meja makan), twist akhir. Pola: kontras + akhir yang membalik nilai.
- **Deadline Excuse (pola pemenang)** (`deadline-excuse-ref1.json`): split eksak (angka + daftar
  tiga draf) + twist akhir ("The deadline got none of them").
- **Pola pemenang kampanye** (lessons-learned): SETIAP baris wajib 1 detail terukur + 1 adegan
  spesifik + 1 twist akhir (fakta baru yang membingkai ulang). Sell Ice R2 #56 (66,6%), baris teks
  terkuat kampanye: dialog spesifik + twist akhir.

**Di mana entry kita berbeda:** referensi top memakai arc naratif panjang / dua orang / kronologi
(Thankful, Monday) atau kontras dua nilai abstrak (Fortune). Entry kita memadatkan pola yang sama
ke SATU kontras konkret dalam satu kalimat: harga terukur (Rp10 ribu vs gratis) + adegan spesifik
(pinggir jalan vs dapur merebus) + twist akhir (yang mahal langsung diteguk, yang gratis justru
harus direbus dulu — kepercayaan terbalik dengan harga). Tidak ada orang kedua, tidak ada
kronologi, tidak ada kutipan — beat keduanya adalah fakta baru (air keran harus direbus), bukan
pernyataan sikap.

**Perangkap yang dihindari:** pola "air sumur buat mandi, air galon buat minum, air mata buat
mantan" (sudah dipakai entry lain di feed bounty ini); klise k5 "air = H2O" generik dan pola harga
"air galon Rp20 ribu vs air sumur gratis — dompetku yang tahu bedanya" (dipakai banyak entry);
observasi samar tanpa poin tajam (k3); lelucon yang butuh setup (k2).

## 4. Kandidat (ditulis di sini saja, BUKAN di entry) + pilihan

Semua kandidat karya sendiri, Bahasa Indonesia, satu baris, ≤140 karakter.

| # | Kandidat | Karakter | Penilaian |
|---|----------|----------|-----------|
| A | Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus dulu baru berani minum. | 119 | **TERPILIH** |
| B | Tidak. Air hujan kutampung semalam Rp0, air PDAM bulan ini Rp87 ribu — yang gratis justru lebih jernih dari yang kubayar. | 121 | Kuat, tapi twist "lebih jernih" butuh kepercayaan pada klaim pengamatan; kalah tajam dari A. |
| C | Tidak. Air cucian beras ibu siram ke cabai tiap pagi, air mineral 600 ml Rp3 ribu kubeli demi gengsi — cabainya subur, dompetku layu. | 133 | Twist paralel bagus, tapi setup "demi gengsi" memperlambat landing (k2) dan 133 karakter mendekati batas. |
| D | Tidak. Air aki Rp8 ribu seliter bikin motorku jalan, air keran gratis bikin perutku jalan — mesin diservis, aku dirawat. | 120 | Wordplay "jalan" lucu, tapi implikasi "dirawat" (opname) butuh satu beat ekstra untuk mendarat (k2/k4). |
| E | Tidak. Air PDAM-ku mati tiap jam 9 malam, air hujan kutampung di ember justru meluap — yang kubayar kabur, yang gratis datang sendiri. | 134 | Personifikasi "kabur/datang" lucu tapi lebih manis daripada tajam (k3 lemah). |

**Pilihan: kandidat A (119 karakter). Alasan per kriteria juri:**

- k1 — Jawaban + alasan: "Tidak" eksplisit; alasan tertanam dalam kontras — air keran tidak
  langsung layak minum (harus direbus), air kelapa langsung diteguk. Pertanyaan "apakah sama dan
  kenapa" terjawab dalam satu baris.
- k2 — Wit langsung mendarat: adegan pinggir jalan vs dapur, tanpa setup; punchline-nya adalah
  kalimat kedua itu sendiri, bukan penjelasan setelahnya.
- k3 — Sharpness: satu poin tajam — kepercayaan terbalik dengan harga. Yang Rp10 ribu dipercaya
  mentah-mentah, yang gratis dicurigai sampai direbus. Bukan observasi samar ("rasanya beda").
- k4 — Clarity: dua klausa paralel, kosakata sehari-hari, terbaca sekali jalan.
- k5 — Originality: sudut air kelapa vs air keran belum ada di klise yang ditandai (bukan H2O,
  bukan galon-vs-sumur, bukan air mata/mantan); detail terukur Rp10 ribu/segelas + adegan spesifik
  + twist akhir (fakta baru: air keran harus direbus) mengikuti pola pemenang tanpa meniru teks
  referensi mana pun.

## 5. Entry terpilih (persis, lengkap)

```
Tidak. Air kelapa Rp10 ribu segelas langsung kuteguk di pinggir jalan, air keran gratis kurebus dulu baru berani minum.
```

## 6. Hasil verifikasi

- `python3 main.py` dijalankan 3×: output byte-identik setiap kali,
  SHA-256 `f63303b0a31027f94a7bc1a29a14208bf153a4e441a3b27ffe79de2a95ceb4cf`.
- `/output/entry.txt`: 119 karakter, 119 byte, UTF-8, satu baris (tanpa newline akhir),
  bukan spasi saja → LOLOS gate 1–140 karakter.
- chmod output: 0644 (diatur `os.chmod` di main.py).
- main.py: hardcode teks, stdlib saja (`os`), deterministik, tanpa network/clock/random/env.
- Kit CLI check: `node cli/makefun.mjs check --kit . --repo <repo>` — kit terverifikasi
  ("kit u-coral-stork-91-apakah-semua-air-sama-09b3382a dev: verified 8 files"); check repo
  meminta repo git (lihat §7) — diulang setelah git init; check transcript (bundle) adalah
  langkah koordinator saat submit, bukan builder.
- Sim-judge vs top rank: BUKAN tugas builder ini (gerbang pra-submit koordinator); referensi top
  rank di atas sudah dibaca dan dipakai sebagai benchmark desain (lihat §3). Skor mock judge
  belum dijalankan — koordinator menjalankan sim-judge sebelum submit.

## 7. Repo & commit

- `main.py`, `LICENSE` (MIT), `README.md`, `BUILD_REPORT.md` (file ini).
- git init + commit lokal dilakukan; TIDAK push, TIDAK buat repo GitHub, TIDAK submit —
  itu langkah koordinator.
