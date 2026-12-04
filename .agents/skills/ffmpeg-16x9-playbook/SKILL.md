---
name: ffmpeg-16x9-playbook
description: Tailored FFmpeg post-production commands for 16:9 (1920x1080, 30fps) MCU explainer videos—clip trimming, normalization, ASS captions, static-EQ audio mixing, and loudnorm.
---

# FFmpeg 16:9 Playbook (MCU Explainers)

All commands target **1920x1080, 30fps, yuv420p, H.264, AAC 192k**.

## 1. Probe Before Editing
```powershell
ffprobe -v error -show_streams -show_format -of json input.mp4
```

## 2. Trim & Mute Fair-Use Identification Clips (3–5s, <=10s)
```powershell
ffmpeg -y -ss 00:01:12 -t 4.5 -i trailer.mp4 -an `
  -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p" `
  -c:v libx264 -preset medium -crf 18 V01-L01-CLIP.mp4
```

## 3. Normalize Any Clip for Concat
```powershell
ffmpeg -y -i input.mp4 `
  -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p" `
  -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -ar 48000 normalized.mp4
```

## 4. Mix Voiceover + Music (Static EQ Carve, No Sidechain Pumping)
```powershell
ffmpeg -y -i video_no_audio.mp4 -i voiceover.mp3 -i music.mp3 `
  -filter_complex "[2:a]acompressor=threshold=-24dB:ratio=4:attack=25:release=450:makeup=3,equalizer=f=1800:width_type=o:width=2.2:g=-6,equalizer=f=350:width_type=o:width=1.5:g=-2,volume=0.16,apad[music];[1:a][music]amix=inputs=2:duration=first:normalize=0[a]" `
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k video_with_audio.mp4
```

## 5. Loudness Normalize Final Master (-16 LUFS)
```powershell
ffmpeg -y -i video_with_audio.mp4 `
  -af "loudnorm=I=-16:TP=-1.5:LRA=11" `
  -c:v copy -c:a aac -b:a 192k final_16x9.mp4
```

## 6. Burn ASS Captions (Bottom-Center 16:9)
```powershell
ffmpeg -y -i input.mp4 -vf "subtitles='captions.ass'" `
  -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -c:a copy captioned.mp4
```

## 7. QA: Detect Black Frames
```powershell
ffmpeg -i final_16x9.mp4 -vf "blackdetect=d=0.5:pix_th=0.10" -an -f null -
```
