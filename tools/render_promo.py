"""Render a short, silent portfolio promo video using Pillow and FFmpeg."""

from __future__ import annotations

import math
import os
from pathlib import Path

import imageio_ffmpeg
from PIL import Image, ImageDraw, ImageFilter, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets" / "portfolio-promo.mp4"
WIDTH, HEIGHT = 1280, 720
FPS = 24
SCENE_SECONDS = 3.8
TRANSITION_SECONDS = 0.45
SCENES = 5
DURATION = SCENE_SECONDS * SCENES

FONT_DIR = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"
FONT_REGULAR = FONT_DIR / "segoeui.ttf"
FONT_BOLD = FONT_DIR / "segoeuib.ttf"
FONT_MONO = FONT_DIR / "consola.ttf"

BG = (9, 11, 16)
WHITE = (239, 242, 248)
MUTED = (157, 166, 183)
BLUE = (125, 166, 255)
CYAN = (111, 218, 216)
PURPLE = (184, 150, 255)
PANEL = (17, 21, 30)
LINE = (44, 52, 68)


def font(size: int, weight: str = "regular") -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if weight == "bold" else FONT_MONO if weight == "mono" else FONT_REGULAR
    return ImageFont.truetype(str(path), size)


def mix(a: tuple[int, ...], b: tuple[int, ...], t: float) -> tuple[int, ...]:
    t = max(0, min(1, t))
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def ease(t: float) -> float:
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


def rounded(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], radius: int,
            fill: tuple[int, ...], outline: tuple[int, ...] | None = None, width: int = 1) -> None:
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def base_frame(time: float, scene_index: int) -> Image.Image:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    cx = int(WIDTH * (0.72 if scene_index % 2 == 0 else 0.3) + math.sin(time * 0.5) * 80)
    cy = int(HEIGHT * 0.42 + math.cos(time * 0.4) * 35)
    glow_color = (42, 55, 88) if scene_index % 2 == 0 else (56, 43, 83)
    glow_draw = ImageDraw.Draw(image)
    for radius in range(460, 0, -10):
        strength = (1 - radius / 460) ** 2 * 0.62
        color = mix(BG, glow_color, strength)
        glow_draw.ellipse((cx - int(radius * 1.4), cy - radius, cx + int(radius * 1.4), cy + radius), fill=color)
    draw = ImageDraw.Draw(image, "RGBA")
    offset = int((time * 8) % 48)
    for x in range(-48 + offset, WIDTH, 48):
        draw.line((x, 0, x, HEIGHT), fill=(100, 120, 160, 13), width=1)
    for y in range(-48 + offset, HEIGHT, 48):
        draw.line((0, y, WIDTH, y), fill=(100, 120, 160, 13), width=1)
    draw.line((58, 68, 1222, 68), fill=(255, 255, 255, 24), width=1)
    draw.text((60, 38), "REVANTH REDDY  /  PORTFOLIO", font=font(14, "mono"), fill=(177, 190, 216, 225))
    draw.text((1055, 38), "2024 — 2026", font=font(13, "mono"), fill=(129, 142, 166, 210))
    draw.line((58, 660, 1222, 660), fill=(255, 255, 255, 24), width=1)
    draw.text((60, 675), "FULL-STACK DEVELOPER  ·  BENGALURU, INDIA", font=font(12, "mono"), fill=(138, 150, 171, 225))
    draw.text((1122, 675), f"{scene_index + 1:02d} / 05", font=font(12, "mono"), fill=(138, 150, 171, 225))
    return image


def title_block(draw: ImageDraw.ImageDraw, y: int, eyebrow: str, title: str, subtitle: str,
                accent: tuple[int, int, int] = BLUE) -> None:
    draw.rounded_rectangle((72, y, 82, y + 13), radius=5, fill=accent)
    draw.text((96, y - 4), eyebrow.upper(), font=font(14, "mono"), fill=accent)
    draw.text((72, y + 38), title, font=font(55, "bold"), fill=WHITE, stroke_width=0)
    draw.text((76, y + 111), subtitle, font=font(20), fill=MUTED)


def draw_intro(image: Image.Image, t: float, local: float) -> None:
    d = ImageDraw.Draw(image, "RGBA")
    p = ease(local / 0.65)
    d.ellipse((845, 130, 1155, 440), outline=(123, 159, 237, 50), width=2)
    d.ellipse((890, 174, 1110, 394), outline=(178, 148, 255, 34), width=2)
    rounded(d, (950, 235, 1050, 335), 24, (20, 29, 48, 255), (109, 153, 255, 150), 2)
    d.text((978, 246), "R", font=font(65, "bold"), fill=BLUE)
    x = 76 + int((1 - p) * -45)
    d.text((x, 204), "JILLELLA VENKATA", font=font(19, "mono"), fill=CYAN)
    d.text((x - 3, 239), "REVANTH REDDY", font=font(64, "bold"), fill=WHITE)
    d.text((x, 328), "Full-Stack Developer", font=font(27), fill=MUTED)
    rounded(d, (x, 398, x + 188, 440), 8, (21, 29, 45, 230), (102, 131, 184, 100))
    d.ellipse((x + 16, 414, x + 24, 422), fill=(91, 215, 172, 255))
    d.text((x + 34, 408), "OPEN TO OPPORTUNITIES", font=font(10, "mono"), fill=(204, 216, 233, 255))
    d.text((78, 510), "A portfolio of ideas built into useful software.", font=font(17), fill=(177, 186, 201, 255))


def draw_build(image: Image.Image, t: float, local: float) -> None:
    d = ImageDraw.Draw(image, "RGBA")
    title_block(d, 137, "01 — WHAT I DO", "Build. Connect. Ship.", "From thoughtful interfaces to dependable APIs and data.")
    rounded(d, (665, 155, 1140, 505), 14, PANEL, (56, 67, 87), 2)
    rounded(d, (665, 155, 1140, 201), 14, (22, 27, 38), (56, 67, 87), 1)
    d.rectangle((665, 188, 1140, 201), fill=(22, 27, 38))
    for i, c in enumerate(((244, 120, 120), (233, 195, 111), (108, 202, 151))):
        d.ellipse((686 + i * 18, 172, 695 + i * 18, 181), fill=c)
    d.text((765, 168), "revanth.js", font=font(12, "mono"), fill=(142, 154, 176))
    lines = [
        ("const", " developer = {", PURPLE),
        ("  focus: ", "'full-stack',", CYAN),
        ("  tools: ", "['React', 'Node.js'],", CYAN),
        ("  data: ", "'PostgreSQL',", CYAN),
        ("  goal: ", "'meaningful products'", CYAN),
        ("};", "", WHITE),
        ("", "", WHITE),
        ("developer", ".build();", BLUE),
    ]
    y = 225
    for lead, tail, color in lines:
        d.text((700, y), lead, font=font(18, "mono"), fill=color)
        indent = d.textlength(lead, font=font(18, "mono"))
        d.text((700 + int(indent), y), tail, font=font(18, "mono"), fill=(214, 221, 233))
        y += 34
    for i, label in enumerate(("FRONTEND", "BACKEND", "DATABASE", "DEPLOY")):
        x = 74 + i * 146
        rounded(d, (x, 520, x + 128, 556), 7, (19, 24, 34, 240), (50, 60, 78, 255))
        d.text((x + 14, 531), label, font=font(11, "mono"), fill=(166, 184, 215, 255))


def draw_projects(image: Image.Image, t: float, local: float) -> None:
    d = ImageDraw.Draw(image, "RGBA")
    title_block(d, 125, "02 — FEATURED PROJECT", "Smart Job Tracker", "A full-stack workspace for the job search.")
    rounded(d, (70, 300, 735, 574), 14, (17, 23, 34, 255), (53, 67, 90), 2)
    rounded(d, (70, 300, 735, 340), 14, (25, 33, 47), (53, 67, 90), 1)
    d.rectangle((70, 329, 735, 340), fill=(25, 33, 47))
    d.text((94, 313), "APPLICATIONS", font=font(11, "mono"), fill=(160, 175, 201))
    d.rounded_rectangle((94, 362, 203, 548), radius=7, fill=(22, 29, 42))
    for i in range(5):
        d.rounded_rectangle((111, 382 + i * 29, 183, 389 + i * 29), radius=3, fill=(65, 81, 109) if i == 1 else (44, 54, 72))
    d.text((230, 365), "YOUR JOB SEARCH", font=font(11, "mono"), fill=(128, 157, 207))
    d.text((230, 388), "Applications", font=font(24, "bold"), fill=WHITE)
    rounded(d, (580, 381, 707, 424), 8, (24, 42, 56), (69, 117, 151))
    d.text((598, 393), "12 ACTIVE", font=font(12, "mono"), fill=CYAN)
    d.line((230, 475, 700, 475), fill=(53, 64, 83), width=1)
    chart = [36, 65, 53, 90, 72, 124, 101, 150]
    for i, h in enumerate(chart):
        x = 247 + i * 54
        d.rounded_rectangle((x, 464 - h // 2, x + 22, 464), radius=4, fill=(104, 146, 224, 190))
    tech = "JWT AUTH  ·  REST API  ·  POSTGRESQL  ·  NEON"
    d.text((772, 326), "TRACK EVERY STEP", font=font(13, "mono"), fill=CYAN)
    d.text((772, 362), "One clear view of", font=font(25, "bold"), fill=WHITE)
    d.text((772, 397), "your applications.", font=font(25, "bold"), fill=WHITE)
    d.text((774, 456), "Secure sign-in, status filters, search,", font=font(14), fill=MUTED)
    d.text((774, 480), "and dashboard stats in one place.", font=font(14), fill=MUTED)
    rounded(d, (772, 522, 1145, 560), 7, (20, 27, 39), (51, 62, 81))
    d.text((791, 533), tech, font=font(10, "mono"), fill=(173, 190, 220))


def draw_experience(image: Image.Image, t: float, local: float) -> None:
    d = ImageDraw.Draw(image, "RGBA")
    title_block(d, 135, "03 — EXPERIENCE", "Learning by shipping.", "Software Development Intern · ApexPlanet · 2024", PURPLE)
    rounded(d, (75, 347, 1203, 562), 14, (16, 20, 29, 235), (47, 55, 72), 1)
    metrics = [("30%", "INPUT EFFICIENCY GAIN", CYAN), ("4 STACKS", "JAVA · JS · .NET · PYTHON", BLUE), ("3 PRACTICES", "DESIGN · REVIEW · TEST", PURPLE)]
    for i, (value, label, color) in enumerate(metrics):
        x = 120 + i * 360
        d.text((x, 387), value, font=font(42, "bold"), fill=color)
        d.text((x, 443), label, font=font(11, "mono"), fill=(159, 171, 191))
        if i < 2:
            d.line((x + 290, 383, x + 290, 515), fill=(49, 58, 75), width=1)
    d.text((78, 590), "Built features, fixed production defects, and automated data collection workflows.", font=font(15), fill=(175, 184, 200))


def draw_close(image: Image.Image, t: float, local: float) -> None:
    d = ImageDraw.Draw(image, "RGBA")
    d.ellipse((493, 112, 786, 405), outline=(112, 162, 248, 45), width=2)
    d.ellipse((529, 148, 750, 369), outline=(166, 132, 246, 35), width=1)
    rounded(d, (602, 218, 678, 294), 19, (21, 31, 49, 255), (109, 153, 255, 140), 2)
    d.text((620, 218), "R", font=font(50, "bold"), fill=BLUE)
    d.text((0, 424), "Let’s build something", font=font(46, "bold"), fill=WHITE, anchor="ma")
    d.text((0, 480), "meaningful.", font=font(46, "bold"), fill=CYAN, anchor="ma")
    rounded(d, (446, 558, 834, 604), 9, (21, 29, 45, 240), (78, 99, 139, 160))
    d.text((640, 571), "revanth15071@gmail.com", font=font(16, "mono"), fill=(224, 232, 245), anchor="ma")
    d.text((640, 624), "github.com/reva599/Portfolio", font=font(11, "mono"), fill=(147, 162, 187), anchor="ma")


DRAWERS = [draw_intro, draw_build, draw_projects, draw_experience, draw_close]


def make_frame(time: float) -> Image.Image:
    index = min(SCENES - 1, int(time / SCENE_SECONDS))
    local = (time - index * SCENE_SECONDS) / SCENE_SECONDS
    current = base_frame(time, index)
    DRAWERS[index](current, time, local)
    if index > 0 and local < TRANSITION_SECONDS / SCENE_SECONDS:
        prior_time = time - (SCENE_SECONDS * (1 - local))
        prior = base_frame(prior_time, index - 1)
        DRAWERS[index - 1](prior, prior_time, 1)
        amount = ease(local * SCENE_SECONDS / TRANSITION_SECONDS)
        current = Image.blend(prior, current, amount)
    return current


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    writer = imageio_ffmpeg.write_frames(
        str(OUTPUT),
        (WIDTH, HEIGHT),
        fps=FPS,
        codec="libx264",
        quality=8,
        pix_fmt_out="yuv420p",
        macro_block_size=1,
        ffmpeg_log_level="error",
        output_params=["-movflags", "+faststart", "-an"],
    )
    writer.send(None)
    frames = int(DURATION * FPS)
    for frame_number in range(frames):
        timestamp = frame_number / FPS
        frame = make_frame(timestamp).convert("RGB")
        writer.send(frame.tobytes())
        if frame_number % (FPS * 5) == 0:
            print(f"Rendered {timestamp:05.1f}s / {DURATION:.1f}s")
    writer.close()
    print(f"Saved {OUTPUT} ({OUTPUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
