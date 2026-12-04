import os
import subprocess
import whisper

WORK_DIR = os.path.dirname(os.path.abspath(__file__))
VO_PATH = os.path.join(WORK_DIR, "vo.mp3")
OUT_PATH = os.path.join(WORK_DIR, "Video_01_Welcome.mp4")

def run(cmd):
    print("RUN:", " ".join(cmd))
    subprocess.run(cmd, check=True)

def fmt_ass_time(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def generate_ass(vo_path, ass_path):
    model = whisper.load_model("base")
    result = model.transcribe(vo_path, word_timestamps=False)
    header = """[Script Info]
Title: Video 01 Welcome
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,54,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,2,80,80,70,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    for seg in result["segments"]:
        start = fmt_ass_time(seg["start"])
        end = fmt_ass_time(seg["end"])
        text = seg["text"].strip().replace("\n", " ")
        lines.append(f"Dialogue: 0,{start},{end},Default,,0,0,0,,{text}\n")
    with open(ass_path, "w", encoding="utf-8") as f:
        f.writelines(lines)

def main():
    ass_path = os.path.join(WORK_DIR, "captions.ass")
    generate_ass(VO_PATH, ass_path)

    # 8 dynamic 16:9 segments synced to the 105.77s Gemini TTS VO
    segments = [
        ("assets/V01-L04-SPIDERMAN-CLIP.mp4", 12, "FAMILIAR HEROES", "SPIDER-MAN • IRON MAN • HULK", True),
        ("assets/V01-L04-HULK-CLIP.mp4", 12, "HULK GETS ANGRY", "BUILDINGS GET NERVOUS", True),
        ("assets/1Drdoomreveal.mp4", 14, "SAME WORLD?", "MARVEL vs DC vs KRRISH", True),
        ("assets/2_stanleyandjack1.avif", 13, "1961 • NEW YORK", "STAN LEE & JACK KIRBY", False),
        ("assets/2jackandstan.png", 12, "REAL-WORLD PROBLEMS", "MARVEL COMICS", False),
        ("assets/V01-L03-CLIP.mp4", 14, "ONE SHARED TIMELINE", "SPIDER-MAN • X-MEN • AVENGERS", True),
        ("assets/V01-L04-XMEN-CLIP.mp4", 14, "1990s BANKRUPTCY", "SONY • FOX • UNIVERSAL", True),
        ("assets/V01-L04-XMEN-TRAILER.mp4", 15, "2008 → DOOMSDAY", "MCU DOOMSDAY COURSE", True),
    ]

    seg_files = []
    for idx, (rel_path, dur, badge, label, is_video) in enumerate(segments, 1):
        inp = os.path.join(WORK_DIR, rel_path)
        out_seg = os.path.join(WORK_DIR, f"seg_{idx}.mp4")
        loop_flag = ["-stream_loop", "-1"] if is_video or rel_path.endswith(".avif") else ["-loop", "1"]
        vf = (
            "scale=1920:1080:force_original_aspect_ratio=increase,"
            "crop=1920:1080,fps=30,setsar=1,"
            f"drawbox=x=1360:y=36:w=520:h=64:color=0xe23636@0.92:t=fill,"
            f"drawtext=text='{badge}':fontcolor=white:fontsize=28:x=1385:y=54,"
            f"drawbox=x=64:y=840:w=780:h=84:color=0x0a0b10@0.85:t=fill,"
            f"drawtext=text='{label}':fontcolor=white:fontsize=38:x=88:y=864"
        )
        run(["ffmpeg", "-y", *loop_flag, "-i", inp, "-t", str(dur), "-vf", vf, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", out_seg])
        seg_files.append(out_seg)

    concat_txt = os.path.join(WORK_DIR, "concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for sf in seg_files:
            f.write(f"file '{os.path.basename(sf)}'\n")

    raw_vid = os.path.join(WORK_DIR, "raw_video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-c", "copy", raw_vid])

    # Subtle dark-cinematic BGM pad synthesized via ffmpeg + loudnorm mix with vo.mp3 + burned-in ASS captions
    bgm_wav = os.path.join(WORK_DIR, "bgm.wav")
    run(["ffmpeg", "-y", "-f", "lavfi", "-i", "sine=frequency=110:duration=110", "-af", "volume=0.04,lowpass=f=220", bgm_wav])

    run([
        "ffmpeg", "-y",
        "-i", raw_vid,
        "-i", VO_PATH,
        "-i", bgm_wav,
        "-filter_complex",
        f"[0:v]ass={os.path.basename(ass_path)}[v];[1:a]loudnorm=I=-16:TP=-1.5:LRA=11[vo];[2:a]volume=0.18[bgm];[vo][bgm]amix=inputs=2:duration=first[a]",
        "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-crf", "20", "-c:a", "aac", "-b:a", "192k",
        "-shortest", OUT_PATH
    ])
    print("Rendered:", OUT_PATH)

if __name__ == "__main__":
    main()
