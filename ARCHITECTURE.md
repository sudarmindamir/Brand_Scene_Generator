# Arsitektur Brand Scene Generator

Dokumen ini menjelaskan komponen dan aliran data saat skill digunakan dari chat web atau dijalankan secara lokal.

## Diagram arsitektur

```mermaid
flowchart LR
    Brief["Brief brand"] --> Agent["AI agent / web chat"]

    subgraph Repo["Repository GitHub"]
        Skill["SKILL.md<br/>alur 6 langkah"]
        Highlights["references/<br/>visual-highlights-matrix.md"]
        Examples["references/<br/>few-shot-datasets.md"]
        Scraper["scripts/<br/>scrape_moodboard.py"]
        Renderer["scripts/<br/>render_board.py"]
    end

    Agent --> Skill
    Skill --> Highlights
    Skill --> Examples
    Agent --> Scenes["Scene list + kata kunci<br/>scenes_keywords.json"]

    Scenes --> Mode{Pilih mode}

    subgraph Local["Mode lokal: terminal + Python 3"]
        Mode -->|Lokal| Scraper
        Scraper --> Search["Bing Images<br/>Pinterest lebih dulu"]
        Search --> Validate["Validasi URL gambar<br/>HEAD, lalu GET range"]
        Validate --> Scraped["scraped_moodboard.json"]
        Scraped --> Renderer
        Renderer --> Html["scene-list-board.html"]
    end

    subgraph Web["Mode web chat: tanpa terminal lokal"]
        Mode -->|Web chat| WebSearch["Web Search bawaan<br/>cari sumber visual"]
        WebSearch --> Links["Tautan gambar/sumber<br/>yang dapat diverifikasi"]
        Links --> WebBoard["HTML board jika fitur file tersedia;<br/>jika tidak, HTML/Markdown di chat"]
    end

    Html --> Browser["Browser / Save as PDF"]
```

## Komponen

| Komponen | Tanggung jawab |
| --- | --- |
| `SKILL.md` | Mengarahkan agent menjalankan workflow strategi brand dan scene list dalam enam langkah berurutan. |
| `references/visual-highlights-matrix.md` | Menjelaskan delapan kategori highlight visual dan batas variasi scene. |
| `references/few-shot-datasets.md` | Memberi contoh acuan untuk struktur dan tingkat detail hasil. |
| `scripts/scrape_moodboard.py` | Membaca kata kunci scene, mengambil kandidat melalui halaman pencarian Bing Images, mendahulukan gambar Pinterest, mencoba pencarian editorial sebagai fallback, lalu memvalidasi URL gambar. |
| `scripts/render_board.py` | Membaca JSON hasil scraper dan menulis satu file HTML mandiri yang memuat scene, label, serta tautan gambar eksternal. |

## Aliran data lokal

1. Agent membaca `SKILL.md` dan dua file referensi sebelum menyusun scene.
2. Agent menyimpan hasil scene dan kata kunci dalam `scenes_keywords.json`. Bentuk utamanya adalah `brand`, `subtitle`, dan `columns`; tiap kolom memuat `stage`, `pov_weight`, dan `scenes`.
3. `scrape_moodboard.py` mencari gambar untuk `columns[].scenes[].keyword`. Untuk setiap kata kunci, skrip mencoba Pinterest lebih dulu, lalu pencarian editorial. Skrip memvalidasi URL gambar dan menyimpan hasil serta `moodboard_images` per kolom ke `scraped_moodboard.json`.
4. `render_board.py` membaca `scraped_moodboard.json` dan menghasilkan `scene-list-board.html`.
5. Browser membuka file HTML. Pengguna dapat mencetaknya atau memilih **Save as PDF**.

```text
Brief
  → agent + SKILL.md + references/
  → scenes_keywords.json
  → scrape_moodboard.py
  → scraped_moodboard.json
  → render_board.py
  → scene-list-board.html
```

## Aliran data web chat

Web chat tidak menjalankan skrip lokal. Agent membaca file repo melalui GitHub, menyusun scene, lalu memakai Web Search bawaan untuk mencari halaman referensi yang nyata. Jika layanan chat dapat membuat file, agent dapat mengembalikan board HTML. Jika tidak, agent memberikan HTML atau ringkasan Markdown di percakapan untuk disimpan pengguna.

Chat web memerlukan akses untuk membaca repo public dan fitur pencarian web untuk verifikasi referensi. Tanpa akses tersebut, unggah `SKILL.md` dan kedua file referensi ke percakapan. Tanpa shell atau runtime Python, jangan menganggap scraper atau renderer telah dijalankan.

## Batasan dan dependensi

- Skrip Python menggunakan standard library, tetapi pencarian gambar memerlukan koneksi internet.
- Scraper membaca hasil halaman HTML Bing Images. Struktur halaman dan ketersediaan gambar dapat berubah, sehingga jumlah hasil tidak dijamin.
- Validasi HTTP hanya memeriksa keterjangkauan URL saat scraper berjalan. Ini tidak menjamin gambar akan tetap tersedia atau dapat dimuat dari semua browser.
- `scene-list-board.html` menyimpan tautan ke gambar eksternal, bukan salinan lokal gambar. Koneksi internet diperlukan untuk memuat gambar di board.
- Scraper tidak memakai API key. Chat web bergantung pada fitur Web Search yang disediakan aplikasi chat.
