# AI Image Editor

**Edit AI-generated images in your browser. No design skills, no Photoshop, no sign-up required.**

AI 圖片編輯器 — 在瀏覽器中編輯 AI 生成的圖片。無需設計技能、無需 Photoshop、無需註冊。

---

## What is this? / 這是什麼？

You generate images with AI (Gemini, Midjourney, DALL-E, Stable Diffusion...), but when you need to tweak them — add text, move a logo, change a label — you're stuck. You don't have Photoshop. You don't know Figma.

This tool solves that. It's a **single HTML file** you open in your browser. Upload any image, add text layers and colored shapes, drag them into position, and export.

你用 AI 生成了圖片，但需要微調時（加文字、移動 logo、換標籤）就卡住了。你沒有 Photoshop，也不會用 Figma。這個工具解決這個問題 — 一個 HTML 檔案，瀏覽器打開就能用。

---

## Features / 功能

| Feature | Description |
|---------|-------------|
| **Text layers** | Add multiple text elements. Change font, size, color, weight. Drag anywhere. |
| **Shape blocks** | Add colored rectangles with adjustable opacity and rounded corners. |
| **Drag & drop** | Upload images by dragging them into the browser. Move layers by dragging. |
| **Flat PNG export** | Merge all layers into a single image file. |
| **Layered ZIP export** | Each layer as a separate transparent PNG + info.json + project.html. Import into Canva/Figma. |
| **Project save** | Export as standalone .html file. Reopen in any browser to continue editing. |
| **Zero dependencies** | Pure HTML/CSS/JS. No build step, no npm, no framework. Works offline after first load. |
| **Dark theme** | Designed for focus. Black/grey palette with blue accent. |

---

## Quick start / 快速開始

### Option 1: Open directly (no install)
1. Download `editor.html` from this repo.
2. Double-click to open in any browser.
3. Start editing.

### Option 2: GitHub Pages (recommended for sharing)
Visit `https://nyctocereusnicola.github.io/ai-image-editor/` — no download needed.

### Option 3: Self-host
Put `index.html` and `editor.html` on any static host (Netlify, Vercel, S3, your own server).

---

## File structure / 檔案結構

```
ai-image-editor/
├── index.html          # Landing page / 落地頁
├── editor.html         # The editor tool / 編輯器
├── README.md           # This file
├── references/         # Prompt templates & style guides (for AI-assisted editing)
│   ├── prompt_templates.md
│   ├── region_styles.md
│   └── platform_specs.md
└── scripts/
    └── image_tools.py  # Python CLI for batch resize/convert/crop
```

---

## Who is this for? / 適合誰？

- **AI image creators** who generate images with Gemini/Midjourney/DALL-E but can't edit them
- **Content creators** who need to add text overlays for social media
- **E-commerce sellers** who need quick product image edits
- **Non-designers** who need to make simple visual adjustments
- **Anyone** who doesn't want to pay for or learn Photoshop

---

## Why not just use Canva/Figma/Photoshop? / 為什麼不用 Canva/Figma/Photoshop？

| | AI Image Editor | Canva | Figma | Photoshop |
|---|---|---|---|---|
| Free | Yes | Freemium | Freemium | No |
| No sign-up | Yes | No | No | No |
| No install | Yes | Web | Web | Desktop |
| Works offline | Yes | No | No | No |
| Layered export | Yes (ZIP) | Limited | Yes | Yes |
| Open source | Yes | No | No | No |

---

## How to deploy to GitHub Pages / 如何部署到 GitHub Pages

1. Fork or clone this repo.
2. Go to **Settings → Pages**.
3. Under "Source", select "Deploy from a branch" and choose `main` (or `gh-pages`).
4. Save. Your site will be live at `https://<your-username>.github.io/ai-image-editor/`.

---

## License

MIT — use it, modify it, share it. Just keep the attribution.

---

## Credits

Built for non-designers who use AI image generators. Part of the [ai-image-editor](https://github.com/nyctocereusnicola/ai-image-editor) project.
