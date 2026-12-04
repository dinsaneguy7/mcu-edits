---
name: mcu-one-pass-playbook
description: One-Pass Build Order and 16:9 HyperFrames motion-design rules adapted from the Living Canvas Playbook for MCU Doomsday explainer videos.
---

# MCU One-Pass Playbook (16:9 HyperFrames)

Adapted from the Living Canvas Playbook for **16:9 (1920x1080, 30fps) HyperFrames** explainers in the *Truly Explained* style.

## 1. One-Pass Build Order (Do Not Reorder)
1. **Lock the script & language** (English, Hindi, or Nepali) using `spoken-vo-mcu-scriptwriter`.
2. **Collect / verify assets** in `Parts/<Part>/<Video>/assets/` against `ASSET_REQUESTS.md`. Missing clips fall back to stylized HyperFrames cards.
3. **Produce the VO spine first:** Generate TTS (via `gemini-api-cli` / Edge-TTS) or use the user's recorded VO. Run Whisper to get **word-level timestamps**.
4. **Build the storyboard & HyperFrames timeline** from those word timestamps (`wordAt(t) = Math.round(t * 30)`). Never hand-tune frame numbers before VO is locked.
5. **Prove the pattern on 1–2 beats** (check frame probes via `hyperframes-cli`), then replicate across the video.
6. **Audio finishing last** in FFmpeg (`-c:v copy` remux so video never re-renders during audio tweaks).

## 2. Visual & Pacing Rules (16:9 Truly Explained Style)
- **2–5 second visual pacing:** Change the visual, overlay label, or camera focus every 2–5 seconds. Never hold a static frame > 3.5s (105 frames); keep subtle 1–2%/s creep zoom on stills.
- **Layered overlays:**
  - Bold condensed all-caps keyword labels (`FLYING SUITS`, `GOD OF THUNDER`).
  - Top-right circular **character badge** (`Tony Stark`) while that character's section runs.
  - Flat icons + red arrows for cause-and-effect / power-change diagrams.
  - Bottom-center **burned-in word-synced captions** (2 lines, white text on dark box).
  - Running trackers: **Infinity Stone tracker** + **Alive/Where/When**.
- **Accent discipline:** One brand-accent color per beat for emphasis words and arrows.

## 3. Audio Mixing Rules
- **Static EQ carve, never sidechain pumping:** Carve 1.8 kHz (`-6 dB`) and 350 Hz (`-2 dB`) on the music bed so the VO sits cleanly on top without audible ducking/pumping.
- **Target:** Music 10–11 dB under VO; final master `-16 LUFS`, True Peak `<= -1.5 dBTP`.
