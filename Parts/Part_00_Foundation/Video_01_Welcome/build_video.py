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

    # 27 rapid 3-4s cuts (1 visual every ~4s) across 105.77s VO
    segments = [
        ("assets/V01-L04-SPIDERMAN-CLIP.mp4", 0, 4, "FAMILIAR HEROES", "SPIDER-MAN", True),
        ("assets/V01-L03-CLIP.mp4", 0, 4, "FAMILIAR HEROES", "IRON MAN • THOR", True),
        ("assets/V01-L04-HULK-CLIP.mp4", 0, 4, "FAMILIAR HEROES", "HULK • SUPERMAN • BATMAN", True),
        ("assets/V01-L04-XMEN-CLIP.mp4", 0, 4, "CULTURAL BRIDGES", "BEN 10 • SHAKTIMAAN • KRRISH", True),
        ("assets/V01-L04-SPIDERMAN-CLIP.mp4", 4, 4, "SPIDER-MAN", "SAVES PEOPLE • NO MONEY", True),
        ("assets/V01-L03-CLIP.mp4", 4, 4, "IRON MAN", "ENGINEERING = SUPERPOWER", True),
        ("assets/V01-L04-XMEN-TRAILER.mp4", 0, 4, "BATMAN", "MONEY + TRAUMA", True),
        ("assets/V01-L04-HULK-CLIP.mp4", 4, 4, "HULK", "BUILDINGS GET NERVOUS", True),
        ("assets/1Drdoomreveal.mp4", 0, 4, "IMAGINE...", "ALL IN THE SAME WORLD", True),
        ("assets/V01-L04-XMEN-CLIP.mp4", 4, 4, "SHARED WORLD", "MEETING & FIGHTING TOGETHER", True),
        ("assets/V01-L04-SPIDERMAN-CLIP.mp4", 8, 4, "WAIT...", "NOT THE SAME UNIVERSE!", True),
        ("assets/V01-L04-XMEN-TRAILER.mp4", 4, 4, "MARVEL vs DC", "LET'S UNDERSTAND THAT FIRST", True),
        ("assets/2_stanleyandjack1.avif", 0, 4, "1961 • NEW YORK", "MARVEL COMICS", False),
        ("assets/2jackandstan.png", 0, 4, "THE CREATORS", "STAN LEE & JACK KIRBY", False),
        ("assets/V01-L03-CLIP.mp4", 8, 4, "REAL-WORLD PROBLEMS", "RENT • ANGER • GUILT", True),
        ("assets/V01-L04-SPIDERMAN-CLIP.mp4", 12, 4, "THE TRICK", "SAME CITY • SAME TIMELINE", True),
        ("assets/V01-L04-XMEN-CLIP.mp4", 8, 4, "SHARED TIMELINE", "TONY STARK WATCHES X-MEN NEWS", True),
        ("assets/2_stanleyandjack1.avif", 0, 4, "1990s CRISIS", "MARVEL NEARLY BANKRUPT", False),
        ("assets/V01-L04-SPIDERMAN-CLIP.mp4", 16, 4, "SOLD-OFF RIGHTS", "SONY GOT SPIDER-MAN", True),
        ("assets/V01-L04-XMEN-CLIP.mp4", 12, 4, "SOLD-OFF RIGHTS", "FOX GOT X-MEN & F4", True),
        ("assets/V01-L04-HULK-CLIP.mp4", 8, 4, "SOLD-OFF RIGHTS", "UNIVERSAL HAD HULK", True),
        ("assets/V01-L04-XMEN-TRAILER.mp4", 8, 4, "THE PROBLEM", "COULDN'T LEGALLY MEET", True),
        ("assets/V01-L03-CLIP.mp4", 12, 4, "2008", "MARVEL STUDIOS BETS EVERYTHING", True),
        ("assets/2jackandstan.png", 0, 4, "THE BEGINNING", "IRON MAN (2008)", False),
        ("assets/V01-L04-XMEN-TRAILER.mp4", 12, 4, "THIS COURSE", "EVERY PIECE IN ORDER", True),
        ("assets/1Drdoomreveal.mp4", 0, 4, "ZERO FILLER", "ROAD TO DOCTOR DOOM", True),
        ("assets/1Drdoomreveal.mp4", 1, 4, "PART 01 → PART 10", "LET'S START!", True),
    ]

    seg_files = []
    for idx, (rel_path, ss, dur, badge, label, is_video) in enumerate(segments, 1):
        inp = os.path.join(WORK_DIR, rel_path)
        out_seg = os.path.join(WORK_DIR, f"seg_{idx}.mp4")
        if is_video:
            pre = ["-ss", str(ss), "-stream_loop", "-1"]
        elif rel_path.endswith(".avif"):
            pre = ["-stream_loop", "-1"]
        else:
            pre = ["-loop", "1"]

        vf = (
            "scale=1920:1080:force_original_aspect_ratio=increase,"
            "crop=1920:1080,fps=30,setsar=1,"
            f"drawbox=x=1360:y=36:w=520:h=64:color=0xe23636@0.92:t=fill,"
            f"drawtext=text='{badge}':fontcolor=white:fontsize=28:x=1385:y=54,"
            f"drawbox=x=64:y=840:w=820:h=84:color=0x0a0b10@0.85:t=fill,"
            f"drawtext=text='{label}':fontcolor=white:fontsize=38:x=88:y=864"
        )
        run(["ffmpeg", "-y", *pre, "-i", inp, "-t", str(dur), "-vf", vf, "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p", out_seg])
        seg_files.append(out_seg)

    concat_txt = os.path.join(WORK_DIR, "concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for sf in seg_files:
            f.write(f"file '{os.path.basename(sf)}'\n")

    raw_vid = os.path.join(WORK_DIR, "raw_video.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-c", "copy", raw_vid])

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
