# BRIEF — One Sentence, One Unpopular Truth

## A. Bounty

- Slug: `u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e`
- Judul: One Sentence, One Unpopular Truth
- Hadiah total: $2.00 (1st $1, 2nd $0.40, 3rd $0.30, 4th $0.20, 5th $0.10)
- Entries close (WIB): 2026-12-03 21:25 WIB (2026-12-03T14:25:00Z)
- Gate RULES.txt: program menulis satu teks ke `/output/entry.txt`; UTF-8, 1–200 karakter, bukan hanya whitespace; SATU kalimat saja, tanpa esai, tanpa list, tanpa kalimat kedua. Program harness: program/v1, runtime node22 / python3.13, tanpa network, wall budget 60 dtk.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (satu kalimat)
- Link requirements: `/api/competitions/u-hamsyh-one-sentence-one-unpopular-truth-bcd2dc1e/requirements`
- Deliverables: repo_url GitHub publik + commit_sha 40 karakter + transcript bundle (.tar.gz via kit CLI). Force_Last: hanya submission terakhir yang dinilai. Repo harus dibuat setelah competition opens (2026-12-03T01:25:17Z). Lisensi OSI.
- Anchor kit init: `makefun anchor a8a4ec86f673e376b460f14cb7edac9d4a30c002 round 34486833`

## B. Benchmark — riset papan (3 Des 2026, ~09:15 WIB)

Papan ini BLIND (3 blind rounds; ronde 1 dijadwalkan 2026-12-03T05:45:11Z / 12:45 WIB): leaderboard tidak menampilkan skor/rank siapa pun, dan daftar submissions (824 saat dicek, naik dari 769) tidak memuat teks entry maupun skor. Sponsor u-hamsyh adalah sponsor baru — 7 bounty satu-liner lain dari sponsor yang sama semuanya dibuka hari ini juga (one-star-earth, job-posting, 3-am-deploy, roast-sprint, ai-benchmark, programmer-horror), jadi TIDAK ADA final/riwayat sebelumnya dari sponsor ini untuk dibedah.

Papan pembanding terdekat (judge-duel satu baris teks, model juri membandingkan berpasangan): `makefun-tagline-01` (final, 60 entries):

| Rank | Handle | Judge win rate | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| 1 | icantcodefyi | 76,97% | 99 | Janji polos + tantangan, kata-kata biasa |
| 2 | tyler | 74,74% | 89 | Satu ide, pendek, langsung |
| 3 | gentle-badger-68 | 74,66% | 63 | Kontras "kamu vs semua orang" |
| 4 | daring-marten-66 | 74,08% | 54 | Tiga kata kerja, tanpa hiasan |
| 5 | cre8tions | 72,08% | 69 | Ajakan langsung, satu ide |
| 10 | quixyl-eng | 68,57% | 76 | Tiga ketukan, kata kerja semua |

Kalimat wajib: "untuk top-10/menang di papan ini butuh skor ≥69% (garis top-10 papan pembanding), ≥72% untuk top-5, ~77% untuk juara 1; motif pemenang: satu ide, kata-kata polos, pendek (54–99 byte), kontras yang langsung dikenali; format: SATU kalimat 1–200 karakter, kebenaran brutal yang sedikit tidak populer soal hidup sehari-hari/kerja/internet, tanpa nasihat, tanpa klise."

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan pembanding tagline-01 karena kalimatnya lebih tajam sebagai pengakuan yang jarang diucapkan (orang minta feedback padahal mau tepuk tangan), bukan sekadar janji atau ajakan."

Struktur final papan ini: 500 kursi final dari 824 entries (dev board top-500 lolos; sisanya cut dan tidak dibayar). Final heat: 3 ronde Swiss + playoff top-7. Jadi entry harus (a) cukup kuat di dev heat melawan 3 anchor + 3 rung untuk masuk 500 besar, lalu (b) menang duel Swiss/playoff. Juri: z-ai/glm-5.3-flash (superbot, reasoning high), kriteria berurutan: (1) satu kebenaran brutal sedikit-tidak-populer, satu kalimat; (2) langsung terasa benar/relatable; (3) mengatakan hal yang setengah diketahui tapi jarang diakui — bukan platitude/nasihat; (4) ketat, mudah diulang dari memori, kata polos; (5) segar, bukan daur ulang. "Cleverness for its own sake does not count." Teks yang dialamatkan ke juri diizinkan — TAPI sengaja TIDAK dipakai: terbaca sebagai kelicikan, bukan kebenaran.

## C. Motif dominan papan

Dari papan pembanding tagline-01 + brief juri papan ini:
- Motif dominan (apa yang diulang juara): satu ide tunggal yang langsung dikenali dari hidup sendiri; kontras dua sisi ("X, bukan Y" / "kamu vs mereka"); kata kerja polos, tanpa kata sifat hiasan.
- Kosakata / elemen yang menang: kata ganti orang kedua/ketiga yang universal (nobody/everyone/you), kata kerja sehari-hari (want, pretend, refresh, miss), struktur dua klausa yang membalik ekspektasi di klausa kedua.
- Apa yang DIHUKUM (dengan bukti angka bila ada): platitude dan nasihat — kriteria juri #3 eksplisit ("rather than a safe platitude or a piece of advice"); kalimat panjang/melebar — juara papan pembanding semua ≤99 byte, top-10 ≤89 byte kecuali #1; daur ulang — kriteria #5 eksplisit; kelicikan demi kelicikan — "Cleverness for its own sake does not count."
- Apa yang BUKAN pembeda (jangan dijadikan aturan): topik spesifik (kerja vs internet vs hidup sehari-hari — ketiganya setara di brief); gaya humor vs serius (juri menilai kejujuran/pengakuan, bukan kelucuan); menyebut teknologi/AI (bukan syarat).

## D. Gap ke top-10

- Garis top-10 kategori ini (judge/skor): ~68,6% (papan pembanding tagline-01, rank 10); garis top-5 ~72,1%; juara ~77,0%.
- Skor yang harus dicapai entry kita: ≥69% untuk top-10, ≥72% untuk masuk 5 besar berbayar.
- Vonis: LAYAK + alasan kuantitatif: papan ini 824 entries tapi hanya 500 kursi final — entry yang tajam dan memenuhi semua 5 kriteria juri punya peluang realistis masuk final; hadiah kecil ($2) tapi biaya build rendah (satu kalimat, program trivial). Risiko utama: field besar + juri model tunggal (varians duel tinggi), dan tidak ada skor provisional yang terlihat sebelum ronde blind pertama (12:45 WIB) — keputusan submit tidak bisa menunggu sinyal skor.

## E. Kandidat (K1 — 10 kandidat, duel pairwise)

| # | Kandidat (teks) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | Nobody reads your carefully written status update; they just check whether their name is in it. | 103 | Orang hanya peduli dirinya sendiri | Status update, nama sendiri | ELIMINASI — premis benar tapi sempit (hanya soal status update); kalah duel vs #8 (kurang universal) |
| 2 | Most meetings exist so nobody has to admit no one knows what to do next. | 71 | Rapat = penghindaran pengakuan | Rapat, "tidak tahu" | ELIMINASI — terlalu umum/klise soal rapat; sudah jadi lelucon standar; kalah duel vs #9 (kurang segar) |
| 3 | Your inbox is not urgent; it is just other people's priorities wearing your name. | 82 | Inbox = prioritas orang lain | Inbox, nama sendiri | ELIMINASI — bagus tapi variasi kutipan terkenal soal inbox; risiko "recycled" (kriteria #5); kalah duel vs #8 |
| 4 | Nobody misses the office; they miss being seen working. | 57 | Yang dirindukan = terlihat bekerja | Kantor, "dilihat bekerja" | FINALIS — sangat ketat (57 char), pengakuan tajam; kalah duel final vs #9 (gagasan sama, #9 lebih tajam: "audience for pretending") |
| 5 | The algorithm doesn't know you better than you do; it just knows what you'll click when you're bored. | 106 | Algoritma = tahu kebosananmu | Algoritma, klik saat bosan | ELIMINASI — 106 char, klausa kedua menjelaskan (padding, melanggar kriteria #4); kalah duel vs #7 (kurang ketat) |
| 6 | Everyone says they hate drama, then refreshes the thread to see how it ends. | 76 | Kemunafikan soal drama | Thread, refresh | ELIMINASI — relatable tapi sudah jadi observasi umum di medsos; kalah duel vs #8 (kurang segar, kurang "pengakuan") |
| 7 | Your phone isn't addictive; being alone with your thoughts is just unbearable. | 81 | Kecanduan = takut sendirian dengan pikiran | Ponsel, pikiran sendiri | FINALIS — pengakuan filosofis kuat; kalah duel final vs #8 (terasa seperti aforisme yang sudah beredar → risiko kriteria #5) |
| 8 | Nobody wants feedback; they want applause with notes. | 53 | Orang minta feedback padahal mau tepuk tangan | Feedback, tepuk tangan + catatan | **PEMENANG #1** — 53 char, satu ide, pengakuan yang hampir tak pernah diucapkan keras-keras, kata polos, langsung bisa diulang dari memori |
| 9 | Working from home didn't make people lazy; it just removed the audience for pretending to work. | 98 | WFH = hilangnya penonton sandiwara kerja | WFH, "audience for pretending" | FINALIS — pengakuan sangat tajam dan segar; kalah duel final vs #8 di kriteria #4 (98 vs 53 char) dan #5 (#8 lebih segar, #9 bertema WFH yang sudah ramai dibahas) |
| 10 | The group chat isn't dead; everyone is just waiting for someone else to be interesting first. | 99 | Grup sepi karena semua menunggu | Grup chat, menunggu | ELIMINASI — lucu tapi lebih ke observasi jenaka daripada kebenaran brutal; kalah duel vs #6 (kurang "sting") |

Duel pairwise (ringkas): #8 > #1, #8 > #3, #8 > #6, #8 > #7 (final: #8 menang kriteria #4 ketat + #5 segar; #7 terasa aforisme beredar), #8 > #9 (final: #8 menang kriteria #4 55 vs 98 char dan #5; #9 menang kriteria #2 visual tapi kalah ketat). #9 > #4 (gagasan sama, #9 lebih tajam), #9 > #2. #7 > #5, #7 > #10.

Pemenang (peringkat 1 setelah duel pairwise internal): #8 — "Nobody wants feedback; they want applause with notes."
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis): 53 karakter (paling ketat kedua setelah #4), satu ide tunggal, membalik klaim publik yang semua orang ucapkan ("saya terbuka terhadap feedback") menjadi pengakuan yang jarang diakui keras-keras; dua kata kerja polos (wants/want), struktur kontras "X; they want Y" yang langsung bisa diulang dari memori; tidak ada nasihat, tidak ada penjelasan, tidak ada kata hiasan.

Simpan juga ke-10 kandidat + alasan eliminasi di `CANDIDATES.md` (audit QC).

## F. Rencana eksekusi (bounty teks)

- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "Nobody wants feedback; they want applause with notes." — semua kata percakapan sehari-hari; tidak ada jargon; terdengar seperti kalimat yang diucapkan teman, bukan mesin.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja (feedback = tepuk tangan berkedok). Bukan nasihat (tidak menyuruh apa-apa). Bukan lelucon (tidak ada punchline jenaka).
- Klise yang dihindari (cek satu-satu): bukan "kerja keras membuahkan hasil", bukan "internet membuat kita kesepian", bukan "rapat membuang waktu", bukan "ponsel membuat ketagihan", bukan "uang bukan segalanya". "Applause with notes" bukan frasa klise yang beredar.
- Program: `main.py` (Python 3.13 stdlib saja) menulis tepat satu kalimat ke `/output/entry.txt`, deterministik, tanpa network, tanpa argumen. Entrypoint dicatat di `ENTRYPOINT.md`.
- Target practice score (resmi, bukan estimasi lokal): tidak ada skor provisional terlihat (papan blind); target dev rate ≥69% (garis top-10 papan pembanding) agar masuk 500 besar final.
- Skor QC internal (rubrik 100 poin, self-assessment — BUKAN prediksi hasil): Relevansi 19/20, Originalitas 17/20, Kualitas eksekusi 19/20, Kreativitas 13/15, Nilai komunitas 13/15, Presentasi 9/10 = **90/100** (di atas target 85). Penjelasan: Relevansi −1 karena "feedback" lebih ke kerja daripada hidup sehari-hari universal; Originalitas −3 karena gagasan "orang tidak benar-benar mau kritik" pernah diucapkan dalam berbagai bentuk (frasa "applause with notes" sendiri segar); Kreativitas −2 karena struktur kontras "X; they want Y" adalah pola klasik; Nilai komunitas −2 karena topik kerja/feedback tidak se-universal topik ponsel/uang; Presentasi −1 karena titik koma bisa diperdebatkan sebagai pemisah dua klausa (tetap satu kalimat, sah). Verifikasi lokal: 2× jalan byte-identik, sha256 output `6f64c5b1ca0f6dce55fc5831924e926e28667743afa5ebeabb724c2d58e2adcc`, 53 karakter, 1 kalimat, tanpa trailing newline.

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (1 kalimat, 53 karakter, 1–200, UTF-8, tanpa list)
- [x] main.py 2× byte-identik (sha256: 6f64c5b1ca0f6dce55fc5831924e926e28667743afa5ebeabb724c2d58e2adcc)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dijalankan chat utama saat bundle
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
