# MCU Doomsday Explainer — End-to-End Pipeline Workflow

This workflow defines **what** we do, **how** we do it, **which skills** run at each stage, and the **conditions** for each step, following the One-Pass Build Order.

---

## Stage 1: Script & Fact Verification
* **Goal:** Write a natural, spoken-human 16:9 script (6–30 min) following the 8-part Master Plan template.
* **Skills Used:** `spoken-vo-mcu-scriptwriter` (+ `search_web` when verifying Section 10 dates/cast/canon).
* **How:**
  1. Pull the video's topic and runtime target from `Planners/MCU Doomsday Explainer Course Master Plan Paper.md`.
  2. Verify any 2025–2026 titles, Earth numbers, or canon status if flagged in Section 10.
  3. Draft the script in the chosen language (**English**, **Hindi**, or **Nepali**) with spoken connectors, zero AI slop, and running tracker updates (Infinity Stones + Alive/Where/When).
* **Condition:** Always runs first. **Lock the script before generating any audio or visuals.**

---

## Stage 2: Asset Planning & Sourcing
* **Goal:** Collect or generate every visual, clip, and audio bed needed for the script's 2–5s beats.
* **Skills Used:** `video-asset-sources`, `find-movie-clips`, `media-download`, `media-use`, `gemini-api-cli`.
* **How & Conditions:**
  1. **Check local folder first:** Scan `Parts/<Part>/<Video>/assets/` for user-supplied files named by Request ID.
  2. **Public-domain / stock visuals:** Use `video-asset-sources` (Wikimedia Commons, Pexels, Pixabay, NASA, Freesound) for backgrounds, gods/mythology art, and SFX.
  3. **Movie / trailer clips (3–5s, ≤10s):** Use `find-movie-clips` + `media-download` when clean, verifiable clips are needed.
  4. **If an asset cannot be found:** Generate an `ASSET_REQUESTS.md` shopping list for you to drop into `assets/`, and use `media-use` / `gemini-api-cli` / HyperFrames placeholders in the meantime.
  5. **Trim & normalize:** Run `ffmpeg-16x9-playbook` to trim clips to 3–5s, mute original audio, and normalize to `1920x1080, 30fps, yuv420p`.

---

## Stage 3: Voiceover & Word-Level Timing (The Spine)
* **Goal:** Produce the continuous narration audio and lock every visual beat to exact frame numbers.
* **Skills Used:** `gemini-api-cli` / `media-use`, `mcu-one-pass-playbook`.
* **How & Conditions:**
  * **If you record your own voice:** Place `V01-L06-VO.wav` (or `.mp3`) in `assets/`.
  * **If using AI TTS:** Generate the voiceover via `gemini-api-cli` (or Edge-TTS) in the chosen language.
  * **Timestamping:** Transcribe the final VO with Whisper to get word-level timestamps (`frame = Math.round(t * 30)`).
* **Condition:** **Never** hand-tune animation frames before the VO is locked.

---

## Stage 4: Storyboard & 16:9 HyperFrames Assembly
* **Goal:** Build the *Truly Explained*-style 16:9 video with 2–5s visual pacing, overlays, and trackers.
* **Skills Used:** `hyperframes`, `hyperframes-registry`, `hyperframes-cli`, `footage-effects`, `varg-video-edit-library`, `mcu-one-pass-playbook`.
* **How:**
  1. Map every narration line to a visual (collected clip, stock, or stylized character card) with a **2–5s** change cadence.
  2. Layer the *Truly Explained* UI: bold all-caps keyword labels, top-right circular character badge, flat icons + red arrows, chapter chips, and running trackers.
  3. Apply `footage-effects` where footage needs stylization, color grading, or cutouts.
  4. **Checkpoint:** Render 1–2 beats first and inspect probe frames via `hyperframes-cli` before rendering the full video.

---

## Stage 5: Audio Finishing, Captions & QA Gate
* **Goal:** Mix VO + music + SFX, burn word-synced captions, and verify final quality.
* **Skills Used:** `ffmpeg-16x9-playbook`, `hyperframes-cli`.
* **How:**
  1. **Audio mix (decoupled):** Mix VO + background music + SFX using static EQ carve (`1.8 kHz -6 dB`, `350 Hz -2 dB`—no sidechain pumping) and normalize to **`-16 LUFS`**, True Peak `<= -1.5 dBTP`.
  2. **Captions:** Burn bottom-center 2-line ASS word-synced captions.
  3. **QA Gate:** Run `blackdetect`, verify runtime, check that all copyrighted clips are ≤10s, and confirm no `must have` asset requests are missing.
