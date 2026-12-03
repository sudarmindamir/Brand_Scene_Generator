# Brand Scene Generator

`brand-scene-generator` adalah Agent Skill untuk mengubah brief brand berbahasa Inggris menjadi scene list berbasis strategi, audit **Visual Storytelling Highlights**, dan visual board perjalanan brand dari A ke Z. Skill ini berisi alur kerja 6 langkah, referensi, scraper gambar, dan pembuat board HTML.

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
