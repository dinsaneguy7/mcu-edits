import os
import subprocess
from PIL import Image, ImageDraw, ImageFont

WORK_DIR = os.path.dirname(os.path.abspath(__file__))
GFX_DIR = os.path.join(WORK_DIR, "assets", "gfx")
SFX_DIR = os.path.join(WORK_DIR, "assets", "sfx")
os.makedirs(GFX_DIR, exist_ok=True)
os.makedirs(SFX_DIR, exist_ok=True)

W, H = 1920, 1080
BG = (10, 11, 16)
RED = (226, 54, 54)
GOLD = (245, 197, 24)
WHITE = (255, 255, 255)
CARD_BG = (22, 25, 36)

def get_font(size):
    for p in ["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def make_cumulative_collage(items, prefix, title):
    font_title = get_font(44)
    font_card = get_font(34)
    cols = 4
    card_w, card_h = 380, 240
    gap = 40
    start_x = (W - (cols * card_w + (cols - 1) * gap)) // 2
    start_y = 240

    for step in range(1, len(items) + 1):
        img = Image.new("RGB", (W, H), BG)
        draw = ImageDraw.Draw(img)
        draw.text((80, 70), title, fill=GOLD, font=font_title)
        for idx in range(step):
            name, color = items[idx]
            r, c = divmod(idx, cols)
            x = start_x + c * (card_w + gap)
            y = start_y + r * (card_h + gap)
            draw.rounded_rectangle([x, y, x + card_w, y + card_h], radius=18, fill=CARD_BG, outline=color, width=5)
            draw.text((x + 28, y + 95), name, fill=WHITE, font=font_card)
        img.save(os.path.join(GFX_DIR, f"{prefix}_{step}.png"))

def make_card(filename, big_text, sub_text, accent=RED):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    f_big = get_font(96)
    f_sub = get_font(42)
    draw.rectangle([120, 420, 136, 640], fill=accent)
    draw.text((170, 430), big_text, fill=WHITE, font=f_big)
    draw.text((170, 560), sub_text, fill=GOLD, font=f_sub)
    img.save(os.path.join(GFX_DIR, filename))

def gen_sfx():
    cmds = [
        ("sfx_pop.wav", "sine=frequency=660:duration=0.08", "afade=t=out:st=0.02:d=0.06,volume=0.5"),
        ("sfx_whoosh.wav", "anoisesrc=d=0.35:c=pink", "bandpass=f=800:w=400,afade=t=in:d=0.1,afade=t=out:st=0.15:d=0.2,volume=0.4"),
        ("sfx_scratch.wav", "sine=frequency=320:duration=0.25", "asetrate=44100*0.6,aresample=44100,volume=0.45"),
        ("sfx_thud.wav", "sine=frequency=75:duration=0.3", "afade=t=out:st=0.05:d=0.25,volume=0.7"),
        ("sfx_cash.wav", "sine=frequency=1480:duration=0.22", "afade=t=out:st=0.04:d=0.18,volume=0.4"),
        ("sfx_riser.wav", "sine=frequency=220:duration=0.8", "afade=t=in:d=0.6,afade=t=out:st=0.6:d=0.2,volume=0.4"),
        ("bgm.wav", "sine=frequency=110:duration=110", "volume=0.04,lowpass=f=220"),
    ]
    for name, src, af in cmds:
        out = os.path.join(SFX_DIR, name)
        subprocess.run(["ffmpeg", "-y", "-f", "lavfi", "-i", src, "-af", af, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    heroes = [
        ("SPIDER-MAN", RED), ("IRON MAN", GOLD), ("SUPERMAN", (59, 130, 246)),
        ("BATMAN", (148, 163, 184)), ("HULK", (34, 197, 94)), ("THOR", (56, 189, 248)), ("KRRISH", GOLD)
    ]
    shows = [
        ("BEN 10", (34, 197, 94)), ("POWER RANGERS", RED), ("TOM & JERRY", GOLD),
        ("SHAKTIMAAN", RED), ("STRANGER THINGS", (220, 38, 38)), ("GAME OF THRONES", (148, 163, 184))
    ]
    make_cumulative_collage(heroes, "collage1", "YOU PROBABLY KNOW...")
    make_cumulative_collage(shows, "collage2", "MAYBE YOU'VE WATCHED...")

    make_card("split_universe.png", "MARVEL vs DC vs KRRISH", "NOT THE SAME SUPERHERO UNIVERSE", RED)
    make_card("1961_title.png", "1961 • NEW YORK", "STAN LEE & JACK KIRBY", GOLD)
    make_card("bankrupt_stamp.png", "1990s: BANKRUPT", "SOLD-OFF MOVIE RIGHTS", RED)
    make_card("wall_universes.png", "LEGAL WALLS", "SONY • FOX • UNIVERSAL", RED)
    make_card("2008_title.png", "2008: IRON MAN", "MARVEL STUDIOS BEGINS", GOLD)
    make_card("roadmap.png", "PART 00 → PART 10", "ZERO FILLER • ROAD TO DOOMSDAY", RED)
    make_card("end_card.png", "LET'S START.", "PART 01 NEXT", GOLD)

    gen_sfx()
    print("Generated all cumulative collages, graphics, and SFX!")

if __name__ == "__main__":
    main()
