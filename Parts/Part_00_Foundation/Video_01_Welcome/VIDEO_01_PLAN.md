# Video 01: Welcome and What Marvel Is — Production Plan

**Series:** MCU Doomsday Explainer Course (`Part_00_Foundation / Video_01_Welcome`)  
**Style:** *Truly Explained* (`jnp0hlnasOs`) — fast, story-driven, 2–5s visual pacing, bold all-caps labels, top-right topic/character badge, burned-in captions, chapter chips. (No rigid 8-part template, no quiz.)  
**Target Length:** ~4:30 – 5:30 (1920x1080, 30fps, 16:9)  
**Language:** English *(can be swapped to Hindi/Nepali before VO generation)*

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
  > "In 2026, Robert Downey Jr. walks back onto a Marvel stage—not as Iron Man, but as Doctor Doom. And if you haven't watched 35+ movies and a dozen shows, that single moment makes zero sense. This course fixes that. Welcome to Part 1: What Marvel actually is."

### Beat 2: The Two Creators (0:25 – 1:15)
- **Visual:** `2_stanleyandjack1.avif` -> `2jackandstan.png` (Ken Burns zoom + halftone comic-dot background, bold label `STAN LEE & JACK KIRBY`, year counter `1961`).
- **VO:**
  > "Before there was a Cinematic Universe, Marvel was just a struggling comic publisher in New York. Then in 1961, Stan Lee and Jack Kirby did something different. Instead of gods who never had a bad day, they wrote heroes with real-world problems—rent, anger, guilt, and bad luck."

### Beat 3: The Comic Universe Explosion (1:15 – 2:10)
- **Visual:** `V01-L03-CLIP.mp4` + HyperFrames animated timeline (`1961 -> 1963 -> 1968`), red arrow callouts connecting `FANTASTIC FOUR`, `SPIDER-MAN`, `X-MEN`, `AVENGERS`.
- **VO:**
  > "And here's the trick that changed everything: all of them lived in the same city, on the same timeline. Spider-Man could swing past the Baxter Building. The X-Men could make the evening news that Tony Stark was watching. It wasn't just separate stories—it was one shared world."

### Beat 4: The Broken Era — Sold-Off Rights (2:10 – 3:30)
- **Visual:** Rapid 3–4s cuts between `V01-L04-SPIDERMAN-CLIP.mp4` (badge: `SONY`), `V01-L04-HULK-CLIP.mp4` (badge: `UNIVERSAL`), `V01-L04-XMEN-CLIP.mp4` & `V01-L04-XMEN-TRAILER.mp4` (badge: `20TH CENTURY FOX`), with a HyperFrames split-screen ownership map.
- **VO:**
  > "Fast forward to the 1990s. Marvel nearly went bankrupt, so they sold the movie rights to their biggest characters just to stay alive. Sony got Spider-Man. Fox got the X-Men and Fantastic Four. Universal had Hulk's distribution. So when movies started coming out, none of them could legally meet."

### Beat 5: Why This Course Exists (3:30 – 4:30)
- **Visual:** HyperFrames animated roadmap showing `Part 00: Foundation` -> `Part 01–09: The Saga` -> `Part 10: Doomsday`, with chapter chips and clean dark-mode typography.
- **VO:**
  > "In 2008, Marvel Studios finally bet everything on making their own connected universe—starting with Iron Man. Over the next videos, we're going to walk through every piece of that puzzle in order, without the filler, so that by the time Doctor Doom arrives, you know every single thread. Let's start."

---

## Next Steps (Once `rea-video` Report Arrives)
1. Compare pacing/caption styling against the `rea-video` breakdown of `ctc9GKudAkI`.
2. Lock VO language (**English**, **Hindi**, or **Nepali**) and generate VO + Whisper word-level timestamps.
3. Build the HyperFrames 16:9 project in `Parts/Part_00_Foundation/Video_01_Welcome/render/` and trigger `.github/workflows/render-video.yml` to render the final MP4 on GitHub Actions.
