# Brand Scene Generator

`brand-scene-generator` adalah Agent Skill untuk mengubah brief brand berbahasa Inggris menjadi scene list berbasis strategi, audit **Visual Storytelling Highlights**, dan visual board perjalanan brand dari A ke Z. Skill ini berisi alur kerja 6 langkah, referensi, scraper gambar, dan pembuat board HTML.

Lihat [dokumentasi arsitektur](ARCHITECTURE.md) untuk diagram komponen dan aliran data pada mode web chat maupun mode lokal.

## Pilih cara pakai

| Cara | Perlu instalasi? | Cocok untuk |
| --- | --- | --- |
| ChatGPT, Gemini, atau Claude lewat web | Tidak | Mencoba skill dengan tautan GitHub dan prompt siap pakai |
| ChatGPT Projects atau Custom GPT | Unggah file satu kali | Memakai skill berulang kali dalam ruang kerja khusus |
| Codex, Claude Code, Cursor, atau Gemini CLI | Ya | Memakai skill dari terminal atau editor |
| Skrip Python | Ya, clone repo | Mengambil referensi gambar dan membuat file HTML secara lokal |

Repo ini harus **public** agar layanan web dapat membaca file melalui tautan.

## Pakai langsung di chat web

Cara ini tidak memerlukan instalasi. Buka ChatGPT, Gemini, atau Claude, aktifkan Web Search/Browsing bila tersedia, lalu salin prompt berikut. Ganti teks dalam kurung siku dengan brief Anda.

```text
Use the Brand Scene Generator skill from this public GitHub repository:
https://github.com/sudarmindamir/Brand_Scene_Generator

Before writing the result, read these files from the repository:
- SKILL.md
- references/visual-highlights-matrix.md
- references/few-shot-datasets.md

Follow the exact six-step workflow in SKILL.md. For Step 6, use web search to find real, verifiable image or source pages. Do not invent image URLs. If you cannot verify a direct image URL, provide the real source page instead.

This is a web chat. If you do not have a local shell or Python runtime, do not claim that you ran the repository scripts. Create the board as a downloadable standalone HTML file if file creation is available. Otherwise, provide the complete HTML in a code block and a concise Markdown scene summary.

Brand brief:
Brand: [Brand name]
Industry: [Industry]
Slogan: [Slogan, or write None]
One-Liner: [What the brand offers and to whom]
Target Audience: [Describe the audience]
Consider List: [Age, lifestyle, occupation, interests, aspirations, culture]
Visual Direction: [Optional photography style, tone, lighting, composition]

Return all six steps, the final curated scene list, a Highlight Balance Audit, verified reference links, and the A-to-Z board.
```

### Jika chat tidak dapat membuka GitHub

Unduh repo sebagai ZIP dari [GitHub](https://github.com/sudarmindamir/Brand_Scene_Generator/archive/refs/heads/main.zip), lalu unggah `SKILL.md` dan kedua file di folder `references/` ke chat. Untuk membuat HTML board dengan skrip, sertakan juga kedua file di folder `scripts/`. Minta chat membaca file yang diunggah sebelum mengolah brief.

### Hasil Step 6 di chat web

Chat web mungkin tidak memiliki akses ke terminal, Python, atau fitur pembuatan file. Jika tidak, chat tetap dapat menyusun scene list dan mencari tautan sumber dengan Web Search, tetapi tidak dapat menjalankan `scrape_moodboard.py` atau `render_board.py`. Minta HTML lengkap sebagai kode, simpan sebagai `scene-list-board.html`, lalu buka file itu di browser.

## Simpan di ChatGPT Projects

Projects memudahkan Anda memakai file skill yang sama untuk beberapa brief.

1. Buat Project baru di ChatGPT.
2. Unduh repo dengan tombol **Code → Download ZIP** di [halaman GitHub](https://github.com/sudarmindamir/Brand_Scene_Generator), lalu ekstrak ZIP.
3. Tambahkan file `SKILL.md`, `references/visual-highlights-matrix.md`, dan `references/few-shot-datasets.md` ke file Project.
4. Untuk meminta board HTML melalui Code Interpreter, tambahkan juga `scripts/scrape_moodboard.py` dan `scripts/render_board.py`.
5. Masukkan instruksi berikut ke Project Instructions:

```text
When I provide a brand brief, read SKILL.md and both files in references/ before responding. Follow the six steps in SKILL.md in order. Use web search for verifiable visual references. Never invent image URLs. If Python or file creation is available, use the provided scripts to create scene-list-board.html; otherwise say so and provide the best available HTML or Markdown output.
```

6. Kirim brief dengan format yang sama seperti prompt web chat di atas.

Nama menu dan fitur dapat berbeda menurut versi ChatGPT atau jenis workspace. Jika Project Files atau Code Interpreter tidak tersedia, gunakan cara unggah file atau prompt web chat.

## Buat Custom GPT

1. Buka GPT Builder dan buat GPT baru.
2. Tempel isi `SKILL.md` ke kolom **Instructions**.
3. Unggah `references/visual-highlights-matrix.md` dan `references/few-shot-datasets.md` ke **Knowledge**.
4. Aktifkan **Web Search** untuk mencari referensi visual.
5. Aktifkan **Code Interpreter & Data Analysis** jika ingin GPT membuat file HTML menggunakan skrip.
6. Unggah `scripts/scrape_moodboard.py` dan `scripts/render_board.py` ke Knowledge bila akan meminta GPT memakai keduanya.
7. Simpan GPT, lalu mulai percakapan dengan brief brand.

Jika GPT tidak dapat menjalankan skrip atau mengunduh berkas, gunakan instruksi web chat dan minta hasil HTML dalam kode.

## Instalasi untuk agent CLI dan editor

Perintah di bawah memakai username GitHub pemilik repo, `sudarmindamir`, dan nama repo yang benar, `Brand_Scene_Generator`.

### Codex

Untuk semua project pada komputer ini:

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git ~/.agents/skills/brand-scene-generator
```

Untuk satu project saja, jalankan dari folder project:

```bash
mkdir -p .agents/skills
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git .agents/skills/brand-scene-generator
```

Mulai sesi Codex baru, lalu minta: `Use the brand-scene-generator skill for this brief: ...`

### Claude Code

Untuk semua project:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git ~/.claude/skills/brand-scene-generator
```

Untuk satu project, jalankan dari folder project:

```bash
mkdir -p .claude/skills
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git .claude/skills/brand-scene-generator
```

Mulai sesi Claude Code baru dan minta Claude memakai skill `brand-scene-generator` pada brief Anda.

### Cursor

Jalankan dari folder project:

```bash
mkdir -p .cursor/skills
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git .cursor/skills/brand-scene-generator
```

Di Agent/Composer, minta Cursor membaca `SKILL.md` dan menggunakan skill tersebut pada brief. Jika versi Cursor Anda tidak memuat folder skills secara otomatis, rujuk file itu langsung di prompt.

### Gemini CLI

```bash
mkdir -p ~/.gemini/skills
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git ~/.gemini/skills/brand-scene-generator
```

Mulai sesi Gemini CLI baru dan minta Gemini memakai skill `brand-scene-generator` pada brief Anda.

### Windows PowerShell

Contoh instalasi global untuk Codex di Windows:

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills"
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git "$HOME\.agents\skills\brand-scene-generator"
```

Untuk agent lain, ganti `.agents\skills` dengan folder skill agent yang sesuai pada instruksi di atas.

### Perbarui atau hapus instalasi

Perbarui salinan yang sudah ada:

```bash
git -C ~/.agents/skills/brand-scene-generator pull
```

Untuk instalasi lokal project, jalankan `git pull` di folder hasil clone. Untuk menghapus skill, hapus hanya folder `brand-scene-generator` yang Anda pasang.

## Jalankan skrip Python secara lokal

Python 3 diperlukan. Kedua skrip memakai standard library Python, jadi tidak perlu `pip install`. Clone repo, lalu jalankan perintah dari folder repo.

### 1. Siapkan `scenes_keywords.json`

Isi file dengan brand, tiga tahap perjalanan, dan scene beserta kata kunci pencarian dalam bahasa Inggris. Contoh:

```json
{
  "brand": "Northstar Coffee",
  "subtitle": "BRAND JOURNEY: ORIGIN → PROCESS → OUTCOME",
  "columns": [
    {
      "stage": "A · ORIGIN",
      "pov_weight": "70%",
      "scenes": [
        {
          "title": "Coffee growers at work",
          "description": "A grower inspects ripe coffee cherries on the branch.",
          "highlight": "Activity",
          "activated_value": "responsibly sourced beans",
          "keyword": "coffee grower inspecting ripe coffee cherries, editorial photography"
        }
      ]
    },
    {
      "stage": "AND BETWEEN · PROCESS",
      "pov_weight": "20%",
      "scenes": [
        {
          "title": "Roasting the beans",
          "description": "A roaster checks a small batch in a working roastery.",
          "highlight": "Environment Storytelling",
          "activated_value": "small-batch roasted",
          "keyword": "small batch coffee roastery working roaster, editorial photography"
        }
      ]
    },
    {
      "stage": "Z · OUTCOME",
      "pov_weight": "10%",
      "scenes": [
        {
          "title": "A morning coffee ritual",
          "description": "A customer pours coffee at home before starting the day.",
          "highlight": "Expression",
          "activated_value": "a calmer morning ritual",
          "keyword": "person pouring coffee at home morning natural light editorial photography"
        }
      ]
    }
  ]
}
```

Ganti contoh ini dengan scene hasil brief Anda. Skrip scraper membaca `columns[].scenes[].keyword`, mencari gambar lewat Bing Images, memprioritaskan Pinterest, mencoba hasil editorial sebagai fallback, lalu memeriksa URL gambar sebelum menyimpan hasil. Ketersediaan hasil bergantung pada situs pencarian dan sumber gambar.

### 2. Cari dan validasi referensi gambar

```bash
python3 scripts/scrape_moodboard.py \
  --input scenes_keywords.json \
  --output scraped_moodboard.json \
  --per-query 2
```

`--per-query` mengatur jumlah gambar yang dicoba disimpan untuk setiap kata kunci. Nilai default-nya `2`.

### 3. Buat board HTML

```bash
python3 scripts/render_board.py \
  --input scraped_moodboard.json \
  --output scene-list-board.html
```

Buka `scene-list-board.html` di browser. Dari browser, gunakan Print lalu Save as PDF jika Anda memerlukan salinan PDF.

## Struktur repo

```text
Brand_Scene_Generator/
├── SKILL.md
├── README.md
├── references/
│   ├── visual-highlights-matrix.md
│   └── few-shot-datasets.md
└── scripts/
    ├── scrape_moodboard.py
    └── render_board.py
```

## Panduan pemula langkah demi langkah

Bagian ini menjelaskan alur dari kosong sampai board terbuka di browser. Ikuti bagian yang sesuai: **web chat** jika hanya ingin membuat ide, atau **Antigravity/CLI** jika ingin menyimpan file dan menjalankan skrip di komputer.

### Kenali file yang dipakai

- `SKILL.md` memberi AI langkah kerja untuk mengubah brief menjadi scene list.
- `references/` berisi aturan variasi visual dan contoh.
- `scripts/scrape_moodboard.py` mencari dan memeriksa gambar berdasarkan kata kunci.
- `scripts/render_board.py` membuat board HTML dari data gambar.
- `scenes_keywords.json` adalah file data kerja yang akan Anda buat sendiri. File ini bukan bagian wajib repo sebelum Anda mulai.
- `scene-list-board.html` adalah hasil akhir yang dibuka di browser.

Urutan singkatnya: **isi brief → buat scene list → simpan sebagai JSON → cari gambar → buat HTML → buka HTML**.

### Siapkan brief pertama

Salin formulir ini ke Notes atau dokumen teks. Ganti contoh di dalam kurung siku. Kalau belum tahu jawabannya, tulis `belum tahu`.

```text
Nama brand:
Kategori brand:
Produk atau layanan:
Siapa audiensnya:
Apa yang dibutuhkan audiens:
Apa pembeda brand:
Tujuan komunikasi:
Jumlah scene yang diinginkan:
Gaya visual yang disukai:
Hal yang harus ditampilkan:
Hal yang harus dihindari:
```

Contoh isian:

```text
Nama brand: Northstar Coffee
Kategori brand: Kopi specialty
Produk atau layanan: Biji kopi lokal untuk diseduh di rumah
Siapa audiensnya: Pekerja muda di Jakarta
Apa yang dibutuhkan audiens: Kopi enak yang mudah dibuat sebelum bekerja
Apa pembeda brand: Biji dibeli dari petani kecil dan disangrai secara lokal
Tujuan komunikasi: Membuat orang mengenal brand
Jumlah scene yang diinginkan: 9
Gaya visual yang disukai: Foto editorial alami, hangat, terasa dekat
Hal yang harus ditampilkan: Petani, proses sangrai, dan momen minum kopi
Hal yang harus dihindari: Kemasan menjadi fokus utama di semua gambar
```

## Web chat biasa: Gemini atau ChatGPT

Web chat cocok untuk menyusun strategi dan scene tanpa memasang program. AI mungkin tidak bisa menjalankan skrip Python di komputer Anda. Kalau begitu, gunakan web chat untuk membuat scene dan JSON, lalu jalankan dua skrip dari CLI seperti dijelaskan di bagian berikut.

### Langkah 1: buka chat

1. Buka [Gemini](https://gemini.google.com/) atau [ChatGPT](https://chatgpt.com/).
2. Mulai percakapan baru.
3. Jika ada pilihan pencarian web, aktifkan saat Anda ingin AI membuka tautan GitHub atau mencari referensi.
4. Salin prompt pertama di bawah ini.
5. Ganti bagian `BRIEF BRAND` dengan formulir yang sudah Anda isi.
6. Kirim prompt.

Prompt pertama untuk ditempel di Gemini atau ChatGPT:

```text
Saya baru pertama kali memakai Brand Scene Generator. Tolong pandu saya dengan bahasa Indonesia yang sederhana dan langkah demi langkah.

Gunakan skill dari repository publik ini:
https://github.com/sudarmindamir/Brand_Scene_Generator

Baca instruksi dan referensi ini sebelum membuat hasil:
https://raw.githubusercontent.com/sudarmindamir/Brand_Scene_Generator/main/SKILL.md
https://raw.githubusercontent.com/sudarmindamir/Brand_Scene_Generator/main/references/visual-highlights-matrix.md
https://raw.githubusercontent.com/sudarmindamir/Brand_Scene_Generator/main/references/few-shot-datasets.md

Kalau Anda tidak bisa membuka tautan, katakan dengan jelas file mana yang perlu saya unggah. Jangan mengatakan sudah membaca file jika Anda belum bisa membukanya.

BRIEF BRAND:
Nama brand: Northstar Coffee
Kategori brand: Kopi specialty
Produk atau layanan: Biji kopi lokal untuk diseduh di rumah
Siapa audiensnya: Pekerja muda di Jakarta
Apa yang dibutuhkan audiens: Kopi enak yang mudah dibuat sebelum bekerja
Apa pembeda brand: Biji dibeli dari petani kecil dan disangrai secara lokal
Tujuan komunikasi: Membuat orang mengenal brand
Jumlah scene yang diinginkan: 9
Gaya visual yang disukai: Foto editorial alami, hangat, terasa dekat
Hal yang harus ditampilkan: Petani, proses sangrai, dan momen minum kopi
Hal yang harus dihindari: Kemasan menjadi fokus utama di semua gambar

Tolong kerjakan seperti ini:
1. Jelaskan strategi brand dengan kata-kata sederhana.
2. Buat scene list sesuai urutan langkah dalam SKILL.md.
3. Untuk setiap scene, beri judul, tahap perjalanan brand, deskripsi gambar, nilai brand yang terlihat, Visual Storytelling Highlight, dan kata kunci pencarian gambar dalam bahasa Inggris.
4. Periksa apakah terlalu banyak scene yang terlihat mirip. Kalau ada, perbaiki.
5. Setelah saya setuju dengan scene list, buat versi JSON valid yang bisa disimpan sebagai scenes_keywords.json untuk skrip di repo.
6. Untuk langkah JSON, keluarkan JSON saja. Jangan gunakan tanda ``` dan jangan beri kalimat di luar JSON.
7. Jangan bilang Anda sudah menjalankan skrip Python atau membuat file lokal kecuali Anda memang punya alat yang melakukannya.
```

### Langkah 2: baca hasil dan minta perubahan

Jangan buru-buru membuat board. Baca scene satu per satu. Kalau ada yang tidak sesuai, kirim koreksi, misalnya:

```text
Scene nomor 4 dan 5 terasa sama. Tolong ubah scene 5 supaya menunjukkan sisi lain dari pengalaman pelanggan. Jangan mengubah pesan utama brand.
```

Kalau hasilnya terlalu umum:

```text
Tolong buat setiap deskripsi lebih mudah dibayangkan. Sebutkan siapa yang terlihat, apa yang sedang dilakukan, di mana lokasinya, dan suasana fotonya. Hindari kalimat seperti “menampilkan kualitas dan kepercayaan” tanpa menjelaskan apa yang terlihat di gambar.
```

Setelah scene list terasa cocok, minta AI mengeluarkan JSON dengan prompt nomor 5 sampai 6 di atas, atau gunakan prompt ini:

```text
Sekarang ubah scene list yang sudah kita setujui menjadi JSON valid untuk scripts/scrape_moodboard.py dan scripts/render_board.py. Ikuti contoh struktur dalam README.md. Setiap scene harus punya title, description, highlight, activated_value, dan keyword. Tulis keyword dalam bahasa Inggris. Keluarkan JSON saja tanpa code fence atau penjelasan.
```

### Langkah 3: simpan jawaban JSON sebagai file

Simpan file di folder kerja Anda, dengan nama tepat `scenes_keywords.json`.

**Di macOS dengan TextEdit:**

1. Buka TextEdit.
2. Pilih **Format → Make Plain Text**. Ini penting supaya file tidak tersimpan sebagai dokumen format kaya.
3. Tempel JSON dari AI.
4. Pilih **File → Save**.
5. Beri nama `scenes_keywords.json`.
6. Pilih folder kerja proyek sebagai tempat menyimpan.
7. Jika TextEdit menanyakan apakah ingin menambahkan `.txt`, pilih untuk tetap memakai `.json`. Pastikan nama akhir bukan `scenes_keywords.json.txt`.

**Di Windows dengan Notepad:**

1. Buka Notepad.
2. Tempel JSON dari AI.
3. Pilih **File → Save As**.
4. Isi nama file dengan `scenes_keywords.json`.
5. Pada **Save as type**, pilih **All files**.
6. Pilih encoding **UTF-8** jika pilihan itu tersedia.
7. Simpan di folder kerja proyek. Pastikan namanya bukan `scenes_keywords.json.txt`.

**Di editor seperti VS Code:**

1. Buka folder kerja proyek.
2. Pilih **New File**.
3. Ketik `scenes_keywords.json` sebagai nama file.
4. Tempel JSON dan tekan **Save**.

Periksa awal dan akhir file. Isinya harus dimulai dengan `{` dan berakhir dengan `}`. Jangan simpan tanda pagar tiga seperti `` ```json `` dari jawaban AI.

## Pakai di Antigravity

Antigravity dapat memakai skill sebagai instruksi yang dikenali otomatis. Untuk cara ini, letakkan repo skill di `.agents/skills/brand-scene-generator/`. Antigravity mendeteksi skill lokal dari folder tersebut, dan Anda dapat memanggilnya dengan `/brand-scene-generator`. Lihat [panduan resmi Agent Skills](https://antigravity.google/docs/skills) dan [panduan resmi memulai Antigravity](https://antigravity.google/docs/getting-started) untuk nama menu terbaru.

Kalau Antigravity belum terpasang, buka [halaman unduh resmi](https://antigravity.google/download), pilih installer untuk komputer Anda, pasang, lalu buka aplikasinya dan masuk dengan akun Google. Langkah di bawah ini memakai aplikasi Antigravity atau IDE-nya. Instalasi aplikasi bisa berbeda sedikit menurut macOS, Windows, atau Linux.

### Langkah 1: buat folder kerja

Folder kerja adalah tempat menyimpan JSON, hasil pencarian gambar, dan HTML. Contoh di bawah memakai folder `northstar-coffee-board`.

**macOS atau Linux, buka Terminal lalu jalankan:**

```bash
mkdir -p ~/Projects/northstar-coffee-board/.agents/skills
cd ~/Projects/northstar-coffee-board/.agents/skills
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git brand-scene-generator
```

**Windows, buka PowerShell lalu jalankan:**

```powershell
New-Item -ItemType Directory -Force "$HOME\Projects\northstar-coffee-board\.agents\skills"
Set-Location "$HOME\Projects\northstar-coffee-board\.agents\skills"
git clone https://github.com/sudarmindamir/Brand_Scene_Generator.git brand-scene-generator
```

Sekarang file `SKILL.md` ada di dalam folder skill. File JSON dan HTML nanti disimpan di folder utama `northstar-coffee-board`, bukan di dalam folder skill.

### Langkah 2: buka folder kerja di Antigravity

1. Buka Antigravity.
2. Buat project baru atau pilih **Add Folder** untuk membuka folder `northstar-coffee-board`.
3. Beri akses workspace jika Antigravity menanyakan apakah Anda memercayai folder tersebut. Pilih hanya folder yang Anda kenal.
4. Buka panel Agent.
5. Mulai percakapan baru.
6. Ketik `/brand-scene-generator`. Pilih skill jika daftar pilihan muncul.
7. Jika skill belum muncul, buka menu **Customizations** untuk memeriksa skill yang ditemukan, lalu mulai percakapan baru setelah folder skill tersedia.

### Langkah 3: kirim prompt awal di Antigravity

Salin prompt ini ke panel Agent. Ganti isi brief dengan brand Anda.

```text
/brand-scene-generator

Saya baru pertama kali memakai skill ini. Kerjakan perlahan dan jelaskan hasil dengan bahasa Indonesia yang sederhana.

Gunakan SKILL.md dan kedua file di references/ dalam skill ini. Ikuti keenam langkahnya secara berurutan.

BRIEF BRAND:
Nama brand: Northstar Coffee
Kategori brand: Kopi specialty
Produk atau layanan: Biji kopi lokal untuk diseduh di rumah
Siapa audiensnya: Pekerja muda di Jakarta
Apa yang dibutuhkan audiens: Kopi enak yang mudah dibuat sebelum bekerja
Apa pembeda brand: Biji dibeli dari petani kecil dan disangrai secara lokal
Tujuan komunikasi: Membuat orang mengenal brand
Jumlah scene yang diinginkan: 9
Gaya visual yang disukai: Foto editorial alami, hangat, terasa dekat
Hal yang harus ditampilkan: Petani, proses sangrai, dan momen minum kopi
Hal yang harus dihindari: Kemasan menjadi fokus utama di semua gambar

Untuk sekarang, buat strategi dan scene list dulu. Jangan menjalankan skrip atau mengubah file. Setelah scene list selesai, tanyakan apakah saya setuju sebelum membuat file JSON.
```

Meminta persetujuan scene list dulu memudahkan Anda memperbaiki ide sebelum AI menyimpan file.

### Langkah 4: minta Antigravity menyimpan JSON

Setelah Anda setuju dengan scene list, kirim:

```text
Saya setuju dengan scene list. Buat file scenes_keywords.json di folder utama workspace ini, sejajar dengan folder .agents. Gunakan JSON valid yang sesuai dengan contoh README.md. Jangan menimpa file lain. Setelah menyimpan, beri tahu nama file dan tampilkan ringkasan jumlah scene.
```

Lihat panel Files atau Explorer. Pastikan `scenes_keywords.json` muncul di folder utama. Buka file itu dan pastikan datanya terlihat benar.

### Langkah 5: minta Antigravity menjalankan skrip

Kirim prompt ini:

```text
Baca --help untuk scripts/scrape_moodboard.py dan scripts/render_board.py di folder skill. Lalu jalankan scraper memakai scenes_keywords.json di folder utama workspace, simpan hasilnya sebagai scraped_moodboard.json di folder utama. Setelah selesai dan hasil JSON tersedia, jalankan renderer dan simpan scene-list-board.html di folder utama. Jangan mengubah file sumber skill. Jika ada perintah yang meminta izin, jelaskan perintahnya sebelum saya menyetujuinya.
```

Jika Antigravity tidak menemukan lokasi skrip, kirim lokasi lengkapnya:

```text
Lokasi skrip adalah .agents/skills/brand-scene-generator/scripts/. File input ada di folder utama workspace.
```

Antigravity CLI dan IDE dapat meminta izin sebelum menjalankan perintah. Baca nama perintahnya, lalu setujui jika perintah itu memang menjalankan skrip di folder kerja yang Anda pilih.

### Langkah 6: buka dan periksa board

1. Cari `scene-list-board.html` di panel Files.
2. Klik kanan file itu dan pilih **Reveal in Finder** atau **Show in Explorer**, jika tersedia.
3. Klik dua kali file HTML untuk membukanya di browser.
4. Periksa judul, teks, dan gambar.
5. Jika gambar kurang cocok, ubah `keyword` untuk scene tersebut di `scenes_keywords.json`.
6. Minta Antigravity menjalankan ulang scraper dan renderer.
7. Untuk PDF, buka HTML di browser, tekan **Print**, lalu pilih **Save as PDF**.

### Pakai Antigravity CLI dari Terminal

Antigravity CLI bernama `agy`. Jika belum terpasang, buka Terminal di macOS/Linux atau PowerShell di Windows dan ikuti perintah installer di [panduan CLI resmi](https://antigravity.google/docs/getting-started). Perintah saat panduan ini ditulis:

**macOS atau Linux:**

```bash
curl -fsSL https://antigravity.google/cli/install.sh | bash
```

**Windows PowerShell:**

```powershell
irm https://antigravity.google/cli/install.ps1 | iex
```

Setelah installer selesai, tutup dan buka lagi Terminal atau PowerShell, lalu periksa:

```bash
agy --version
```

Jika versi muncul, masuk ke folder kerja dan mulai sesi:

```bash
cd ~/Projects/northstar-coffee-board
agy
```

Saat kotak prompt muncul, panggil `/brand-scene-generator` dan tempel prompt Antigravity di atas. Perintah `agy` membuka sesi interaktif. Antigravity juga menyediakan `agy -i "prompt"` untuk membuka sesi dengan prompt awal, tetapi untuk pemula sesi interaktif lebih mudah karena Anda dapat meninjau setiap langkah. Lihat [panduan CLI resmi](https://antigravity.google/docs/cli/getting-started).

## Jalankan skrip secara manual tanpa meminta AI menjalankannya

Gunakan bagian ini jika Anda lebih nyaman menyalin perintah sendiri ke Terminal atau PowerShell. Pastikan `scenes_keywords.json` sudah ada di folder kerja.

**macOS atau Linux:**

```bash
cd ~/Projects/northstar-coffee-board
python3 .agents/skills/brand-scene-generator/scripts/scrape_moodboard.py \
  --input scenes_keywords.json \
  --output scraped_moodboard.json \
  --per-query 2

python3 .agents/skills/brand-scene-generator/scripts/render_board.py \
  --input scraped_moodboard.json \
  --output scene-list-board.html

open scene-list-board.html
```

**Windows PowerShell:**

```powershell
Set-Location "$HOME\Projects\northstar-coffee-board"
py .agents\skills\brand-scene-generator\scripts\scrape_moodboard.py --input scenes_keywords.json --output scraped_moodboard.json --per-query 2
py .agents\skills\brand-scene-generator\scripts\render_board.py --input scraped_moodboard.json --output scene-list-board.html
Start-Process .\scene-list-board.html
```

Kalau perintah `python3` atau `py` tidak ditemukan, pasang Python 3 terlebih dahulu. Kedua skrip memakai standard library Python, jadi tidak perlu memasang paket dengan `pip`.

## Kalau ada masalah

- **Gemini atau ChatGPT tidak bisa membuka file:** unduh ZIP repo dari GitHub, ekstrak, lalu unggah `SKILL.md` dan folder `references/` ke chat. Jika ingin AI memeriksa skrip juga, unggah folder `scripts/`.
- **Skill tidak muncul di Antigravity:** pastikan letaknya `.agents/skills/brand-scene-generator/SKILL.md`, nama folder dan `name` di YAML sama-sama `brand-scene-generator`, lalu mulai percakapan baru.
- **JSON tidak bisa dibaca:** pastikan file bernama `scenes_keywords.json`, bukan `.txt`, tidak memiliki code fence, dan kurung kurawalnya berpasangan.
- **Scraper tidak mendapat cukup gambar:** coba kata kunci bahasa Inggris yang lebih spesifik. Hasil pencarian dapat berubah.
- **Board tidak terbuka:** pastikan `scene-list-board.html` dibuat di folder kerja dan ukuran file tidak nol.
- **AI mengatakan skrip sudah jalan tetapi file tidak ada:** minta AI menunjukkan lokasi file yang dibuat. Anda juga dapat menjalankan perintah manual di atas dari Terminal.
