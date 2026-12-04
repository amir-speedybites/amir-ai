# Amir AI — Installable PWA

Amir ka apna AI assistant — phone par install hone wali proper app (PWA).
Chat, kahani, caption, hashtags, video plan, AI tasveer, thumbnail text,
tarjuma, hisaab, idea generator — aur naya **Video Banao** tool jo photos
se asal video file (WebM) banata hai.

## Files

| File | Kaam |
|---|---|
| `index.html` | Poori app (aik file) — chat + 11 tools |
| `manifest.webmanifest` | PWA manifest (naam "Amir AI", standalone) |
| `sw.js` | Service worker — app shell offline cache |
| `icon-192.png` / `icon-512.png` | App icons (192 / 512) |
| `icon-512-maskable.png` | Maskable icon (Android adaptive icon) |
| `apple-touch-icon.png` | iOS touch icon (180) |
| `server.py` | Chhota static server (Railway) — sahi MIME types ke saath |
| `Dockerfile` | Railway build — `python:3.12-slim` + `server.py` |
| `railway.json` | Railway deploy config |

## Features

- **Installable PWA**: Chrome mein kholo → Install / Add to Home screen → "Amir AI"
  icon ke saath app ki tarah khulti hai. Service worker app shell cache karta
  hai (offline bhi khulti hai; Gemini chat ke liye internet chahiye).
- **Key save**: Gemini API key aik dafa daalo — "Key save rakho" tick ho to key
  sirf is phone ke browser (localStorage) mein rehti hai aur agle dafa khud
  connect ho jati hai. "Key hatao / bhool jao" button se kabhi bhi hata sakte ho.
  Key kahin aur nahi jati, server par save nahi hoti.
- **Video Banao (11th tool)**: Photos chuno (device se, ya Tasveer tool wali
  image), title + har photo ka caption likho, size chuno (Vertical 720×1280 /
  Square / Landscape) — **Download karo** se `.webm` video file milegi jo
  Facebook / YouTube / TikTok par seedha upload hoti hai. Sachai se: ye
  slideshow-style video hai (photos + text, halka zoom) — AI film clips nahi
  banata, aur video mein awaz nahi hoti.

## GitHub repo bananay ke steps (aik dafa)

1. GitHub kholo: https://github.com/new
2. Owner: `amir-speedybites`, Repository name: `amir-ai`, Public, README add mat karo.
3. "Create repository" dabao.
4. Phir is folder se push karo:

```bash
cd ~/workspace/amir-ai-pwa
git init
git add -A
git commit -m "Amir AI PWA — installable app + Video Banao + key save"
git branch -M main
git remote add origin git@github.com:amir-speedybites/amir-ai.git
GIT_SSH_COMMAND='ssh -F /home/hatch/.ssh/config' git push -u origin main
```

## Railway deploy steps (aik dafa, dashboard se)

Railway auto-deploy kharab hai — har push ke baad dashboard se manual Update
karna parta hai (Speedy Bites ki tarah).

1. https://railway.app/ kholo → **New Project** → **Deploy from GitHub repo**.
2. Repo chuno: `amir-speedybites/amir-ai` (GitHub App pehle se connected hai).
3. Service ban jayegi — Dockerfile khud detect ho jayega, koi variable nahi chahiye.
4. Service → **Settings → Networking → Generate Domain** dabao.
5. Domain milega, masalan `https://amir-ai-production.up.railway.app/`
   — yehi live install URL hai.
6. Deploy hone ke baad check karo: `/manifest.webmanifest` aur `/sw.js` khulne
   chahiye, aur Chrome mein Install ka option ana chahiye.

**Update karne ke liye (har push ke baad):** Railway dashboard → service →
**Settings → Check for updates → Update** (auto-deploy kaam nahi karta).

## Phone par install karne ke steps (user)

1. Chrome mein live URL kholo (masalan `https://amir-ai-production.up.railway.app/`).
2. App ke upar **"Install karo"** wala sabz banner aayega — dabao.
   (Na aaye to Chrome ke 3 dots → **Install app** / **Add to Home screen**.)
3. Home screen par **Amir AI** icon ban jayega — phir app ki tarah khulegi.
4. Pehli dafa **AI Key Connect** mein free Gemini key daalo (aistudio.google.com/apikey
   se milti hai) — "Key save rakho" tick ho to dobara nahi dalni paregi.

## Notes

- Gemini API key kabhi bhi code/repo mein nahi hai — user khud app mein dalta hai.
- Koi paid service nahi — Railway $5 free-trial credit par chalta hai.
- Video Banao WebM banata hai (vp9/vp8) — Android Chrome mein supported hai.
