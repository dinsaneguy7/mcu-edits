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

    # Cumulative pop-ins (Beat 1) + original graphics & beats synced to 105.77s VO
    segments = [
        ("assets/gfx/collage1_1.png", 1.0),
        ("assets/gfx/collage1_2.png", 1.0),
        ("assets/gfx/collage1_3.png", 1.0),
        ("assets/gfx/collage1_4.png", 1.0),
        ("assets/gfx/collage1_5.png", 1.0),
        ("assets/gfx/collage1_6.png", 1.0),
        ("assets/gfx/collage1_7.png", 2.0),
        ("assets/gfx/collage2_1.png", 1.0),
        ("assets/gfx/collage2_2.png", 1.0),
        ("assets/gfx/collage2_3.png", 1.0),
        ("assets/gfx/collage2_4.png", 1.0),
        ("assets/gfx/collage2_5.png", 1.0),
        ("assets/gfx/collage2_6.png", 3.0),
        ("assets/gfx/split_universe.png", 18.0),
        ("assets/gfx/1961_title.png", 22.0),
        ("assets/gfx/bankrupt_stamp.png", 10.0),
        ("assets/gfx/wall_universes.png", 10.0),
        ("assets/gfx/2008_title.png", 10.0),
        ("assets/gfx/roadmap.png", 12.0),
        ("assets/gfx/end_card.png", 8.0),
    ]

    seg_files = []
    for idx, (rel_path, dur) in enumerate(segments, 1):
        inp = os.path.join(WORK_DIR, rel_path)
        out_seg = os.path.join(WORK_DIR, f"seg_{idx}.mp4")
        run(["ffmpeg", "-y", "-loop", "1", "-i", inp, "-t", str(dur), "-vf", "scale=1920:1080,fps=30,setsar=1", "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", out_seg])
        seg_files.append(out_seg)

    concat_txt = os.path.join(WORK_DIR, "concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for sf in seg_files:
            f.write(f"file '{os.path.basename(sf)}'\n")

    raw_vid = os.path.join(WORK_DIR, "raw_video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-c", "copy", raw_vid])

    bgm_wav = os.path.join(WORK_DIR, "assets", "sfx", "bgm.wav")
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
