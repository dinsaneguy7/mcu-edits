# Video 01: Welcome and What Marvel Is — Production Plan

**Series:** MCU Doomsday Explainer Course (`Part_00_Foundation / Video_01_Welcome`)  
**Style:** *Truly Explained* (`jnp0hlnasOs`) — fast, story-driven, 2–5s visual pacing, bold all-caps labels, top-right topic/character badge, burned-in captions, chapter chips. (No rigid 8-part template, no quiz.)  
**Target Length:** ~4:30 – 5:30 (1920x1080, 30fps, 16:9)  
**Language & Tone:** **Nepali + English Mix** — casual friend tone (`यार` / `भाइ` / `ब्रो`, cozy, zero high-respect `तपाईं` / `हजुर`).

---

## Available Assets (`Parts/Part_00_Foundation/Video_01_Welcome/assets/`)
- `1Drdoomreveal.mp4` — RDJ / Doctor Doom Comic-Con reveal hook
- `2_stanleyandjack1.avif` — Stan Lee & Jack Kirby photo
- `2jackandstan.png` — Stan Lee & Jack Kirby cutout/portrait
- `V01-L03-CLIP.mp4` — Marvel Comics / early era clip
- `V01-L04-HULK-CLIP.mp4` — Hulk clip
- `V01-L04-SPIDERMAN-CLIP.mp4` — Spider-Man clip
- `V01-L04-XMEN-CLIP.mp4` — X-Men clip
- `V01-L04-XMEN-TRAILER.mp4` — X-Men trailer clip

---

## Shot-by-Shot Script & Visual Plan

### Beat 1: The Hook (0:00 – 0:25)
- **Visual:** `1Drdoomreveal.mp4` (full-bleed 16:9, subtle dark vignette + `DOOMSDAY` bold all-caps label + top-right badge: `AVENGERS: DOOMSDAY`).
- **VO:**
  > "सन् २०२६ मा Robert Downey Jr. फेरि Marvel को stage मा आउँछ यार—तर Iron Man बनेर हैन, Doctor Doom बनेर। अनि यदि तिमीले ३५+ movies र दर्जनौं shows हेरेको छैनौ भने, त्यो एउटै moment को कुनै sense नै लाग्दैन। त्यही भएर हामीले यो course बनाको। Welcome to Part 1: आखिर Marvel के हो त?"

### Beat 2: The Two Creators (0:25 – 1:15)
- **Visual:** `2_stanleyandjack1.avif` -> `2jackandstan.png` (Ken Burns zoom + halftone comic-dot background, bold label `STAN LEE & JACK KIRBY`, year counter `1961`).
- **VO:**
  > "Cinematic Universe बन्नु भन्दा अगाडि, Marvel बस New York को एउटा struggle गरिरहेको comic publisher थियो। अनि 1961 मा, Stan Lee र Jack Kirby ले एउटा दामी काम गरे। सधैं perfect देखिने god-level heroes को सट्टा, उनीहरूले real-world problem भएका heroes लेखे—rent तिर्न गाह्रो, रिस, guilt, अनि bad luck।"

### Beat 3: The Comic Universe Explosion (1:15 – 2:10)
- **Visual:** `V01-L03-CLIP.mp4` + HyperFrames animated timeline (`1961 -> 1963 -> 1968`), red arrow callouts connecting `FANTASTIC FOUR`, `SPIDER-MAN`, `X-MEN`, `AVENGERS`.
- **VO:**
  > "अनि यहाँ एउटा यस्तो trick थियो जसले सबैथोक change गर्दियो: यिनीहरू सबै एउटै शहरमा, एउटै timeline मा बस्थे। Spider-Man उड्दै Baxter Building को छेउबाट जान सक्थ्यो। X-Men को news Tony Stark ले TV मा हेर्न सक्थ्यो। यो छुट्टाछुट्टै story मात्र थिएन ब्रो—यो एउटै shared world थियो।"

### Beat 4: The Broken Era — Sold-Off Rights (2:10 – 3:30)
- **Visual:** Rapid 3–4s cuts between `V01-L04-SPIDERMAN-CLIP.mp4` (badge: `SONY`), `V01-L04-HULK-CLIP.mp4` (badge: `UNIVERSAL`), `V01-L04-XMEN-CLIP.mp4` & `V01-L04-XMEN-TRAILER.mp4` (badge: `20TH CENTURY FOX`), with a HyperFrames split-screen ownership map.
- **VO:**
  > "अब 1990s तिर जाऔं। Marvel झन्डै bankrupt भइसकेको थियो, त्यही भएर बाँच्नकै लागि उनीहरूले आफ्ना ठूला characters को movie rights बेचिदिए। Sony ले Spider-Man लग्यो। Fox ले X-Men र Fantastic Four लग्यो। Universal सँग Hulk को distribution थियो। त्यसैले जब movies बन्न थाल्यो, यिनीहरू कोही पनि legally सँगै देखिनै पाएनन्।"

### Beat 5: Why This Course Exists (3:30 – 4:30)
- **Visual:** HyperFrames animated roadmap showing `Part 00: Foundation` -> `Part 01–09: The Saga` -> `Part 10: Doomsday`, with chapter chips and clean dark-mode typography.
- **VO:**
  > "2008 मा Marvel Studios ले finally आफ्नै connected universe बनाउने risk लियो—Iron Man बाट सुरु गरेर। अब आउने videos मा हामी त्यो puzzle को हरेक piece क्रमशः हेर्छौं, बिना कुनै boring filler—ताकि Doctor Doom आउने बेला सम्म तिमीलाई हरेक thread थाहा होस्। ल, सुरु गरौं!"

---

## Next Steps
1. Compare pacing/caption styling once `rea-video` breakdown of `ctc9GKudAkI` finishes.
2. Record or generate casual Nepali-English VO + Whisper word-level timestamps.
3. Build the HyperFrames 16:9 project in `Parts/Part_00_Foundation/Video_01_Welcome/render/` and trigger `.github/workflows/render-video.yml` to render the final MP4 on GitHub Actions.
