# Hebei Tianyi Power — English Official Showcase Website

A mobile-first, lightweight industrial showcase website built for **Hebei Tianyi Electric Appliance Co., Ltd. (Tianyi Power)**, focusing on three core pillars:

1. **Factory & Manufacturing** (`#factory`): Aerial campus overview, 8 visually verified campus, workshop & team photos (mobile touch-swipe + fullscreen lightbox), and 1991–2025 manufacturing milestones.
2. **Product Portfolio** (`#products` & `/products/[slug]`): All 7 battery series (TY AGM, TG Gel, Pb-C Lead-Carbon, HR High-Rate, FT Front-Terminal, CN Long-Life, Li-ion LFP ESS) with instant mobile bottom-sheet model lookup and one-tap WhatsApp/Email RFQ.
3. **Honors & Certifications** (`#certifications`): 13 verified ISO 9001, CE, SGS, MSDS, and National High-Tech Enterprise credentials with fullscreen zoom preview and pinned navigation controls.
4. **8-Language Instant Switcher & RTL Support**: Supports **English (`en`), Simplified Chinese (`zh`), Arabic (`ar` with automatic RTL layout), Spanish (`es`), German (`de`), French (`fr`), Italian (`it`), and Russian (`ru`)** — automatically follows mobile system language on first visit and supports shareable `?lang=ar` / `?lang=es` links.

---

## Tech Stack

- **Framework**: [Astro 5](https://astro.build/) (Zero-bloat static HTML output)
- **Styling**: [Tailwind CSS v4](https://tailwindcss.com/) (Mobile-first responsive design, tabular numeric typography, iOS safe-area bottom navigation)
- **Hosting Ready**: Pre-configured for **GitHub + Cloudflare Pages** (or GitHub Pages)

---

## Local Development

```powershell
# 1. Install dependencies
npm install

# 2. Start local dev server (http://localhost:4321)
npm run dev

# 3. Build production static files into ./dist
npm run build

# 4. Preview production build locally
npm run preview
```

---

## Deployment Guide (GitHub + Cloudflare Pages)

### Step 1: Push Code to GitHub

```powershell
git init
git add .
git commit -m "feat: initial mobile-first Tianyi Power showcase website"
git branch -M main
git remote add origin https://github.com/<YOUR_GITHUB_USERNAME>/<YOUR_REPO_NAME>.git
git push -u origin main
```

### Step 2: Connect to Cloudflare Pages (Recommended)

1. Log in to the [Cloudflare Dashboard](https://dash.cloudflare.com/) → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
2. Select your GitHub repository.
3. Configure build settings:
   - **Framework preset**: `Astro`
   - **Build command**: `npm run build`
   - **Build output directory**: `dist`
   - **Node.js version**: `20` or `22` (automatic on Cloudflare Pages)
4. Click **Save and Deploy**. Every future `git push` to `main` will automatically build and deploy globally.
