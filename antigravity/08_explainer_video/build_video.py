import math
import pathlib
import subprocess
import wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = pathlib.Path(__file__).resolve().parent
FONT_BOLD = r"C:\Windows\Fonts\msjhbd.ttc"
FONT_REG = r"C:\Windows\Fonts\msjh.ttc"

W, H = 1920, 1080
FPS = 30
DURATION = 21.0
TOTAL_FRAMES = int(FPS * DURATION)  # 630 frames

# Colors (Warm Cream Editorial Chalkboard Palette)
BG = (246, 243, 234)
INK = (20, 32, 46)
MUTED = (90, 106, 122)
BOARD_BG = (255, 255, 255)
BOARD_BORDER = (214, 208, 196)
TRI_COLORS = [
    (38, 115, 118),   # T1: Deep Teal
    (217, 130, 43),   # T2: Warm Amber
    (52, 138, 122),   # T3: Sage Teal
    (230, 158, 66),   # T4: Golden Amber
]
C2_FILL = (254, 243, 199)
C2_STROKE = (217, 119, 6)
A2_FILL = (219, 234, 254)
A2_STROKE = (37, 99, 235)
B2_FILL = (209, 250, 229)
B2_STROKE = (5, 150, 105)
SUB_BG = (18, 28, 40)


def ease_in_out_cubic(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 4 * t * t * t if t < 0.5 else 1 - pow(-2 * t + 2, 3) / 2


def ease_out_cubic(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - pow(1 - t, 3)


def generate_audio(wav_path: pathlib.Path):
    sr = 48000
    n = int(sr * DURATION)
    t = np.linspace(0, DURATION, n, endpoint=False)

    # Gentle warm ambient pad using C major pentatonic chord progression
    # Chords: Cmaj7 -> Am7 -> Fmaj7 -> G6 -> Cmaj9
    chords = [
        (0.0, 4.5, [261.63, 329.63, 392.00, 493.88]),
        (4.5, 9.0, [220.00, 261.63, 329.63, 392.00]),
        (9.0, 13.5, [174.61, 220.00, 261.63, 329.63]),
        (13.5, 17.5, [196.00, 246.94, 293.66, 329.63]),
        (17.5, 21.0, [261.63, 329.63, 392.00, 523.25]),
    ]
    stereo = np.zeros((n, 2), dtype=np.float64)

    for s_t, e_t, freqs in chords:
        mask = (t >= s_t) & (t < e_t)
        lt = t[mask] - s_t
        dur = e_t - s_t
        env = np.sin(np.pi * np.clip(lt / dur, 0, 1)) ** 0.7
        pad = np.zeros_like(lt)
        for idx, f in enumerate(freqs):
            pad += 0.22 * np.sin(2 * np.pi * f * lt) + 0.06 * np.sin(2 * np.pi * (f * 2.0) * lt)
        pan = 0.5
        stereo[mask, 0] += pad * env * (0.9 + 0.1 * np.sin(lt * 1.2))
        stereo[mask, 1] += pad * env * (0.9 + 0.1 * np.cos(lt * 1.2))

    # Synced soft marimba/chime notes at key animation beats
    beats = [
        (0.3, 523.25),   # Intro square
        (2.5, 587.33),   # Triangles appear
        (5.5, 659.25),   # c^2 highlight
        (7.8, 523.25),   # T1 slide
        (10.6, 587.33),  # T2 slide
        (13.4, 659.25),  # a^2 & b^2 reveal
        (17.2, 783.99),  # Finale chord cue
        (17.5, 1046.50), # Finale octave sparkle
    ]
    for bt, freq in beats:
        idx0 = int(bt * sr)
        blen = int(1.35 * sr)
        if idx0 >= n:
            continue
        end = min(n, idx0 + blen)
        lt = np.arange(end - idx0) / sr
        env = np.exp(-lt * 4.2) * (1.0 - np.exp(-lt * 120.0))
        tone = 0.24 * np.sin(2 * np.pi * freq * lt) + 0.08 * np.sin(2 * np.pi * freq * 2.0 * lt)
        stereo[idx0:end, 0] += tone * env * 0.95
        stereo[idx0:end, 1] += tone * env * 1.05

    # Global fade-in / fade-out and soft limiting
    fade_in = np.minimum(1.0, t / 0.4)
    fade_out = np.minimum(1.0, (DURATION - t) / 0.7)
    stereo *= (fade_in * fade_out)[:, None] * 0.42
    stereo = np.tanh(stereo)

    pcm = (stereo * 32767.0).astype(np.int16)
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    print(f"Generated audio: {wav_path.name}")


def load_font(path, size):
    return ImageFont.truetype(path, size)


F_BADGE = load_font(FONT_BOLD, 24)
F_TITLE = load_font(FONT_BOLD, 46)
F_H2 = load_font(FONT_BOLD, 34)
F_BODY = load_font(FONT_REG, 27)
F_FORMULA = load_font(FONT_BOLD, 56)
F_SUB_SUP = load_font(FONT_BOLD, 34)
F_LBL = load_font(FONT_BOLD, 30)
F_LBL_SUP = load_font(FONT_BOLD, 20)
F_SUB = load_font(FONT_BOLD, 34)
F_TAG = load_font(FONT_BOLD, 22)


def draw_formula_line(draw, x, y, parts, fill=INK, big_font=F_FORMULA, sup_font=F_SUB_SUP):
    """Draw mathematical expressions with cleanly raised superscripts."""
    cx = x
    for text, is_sup, col in parts:
        f = sup_font if is_sup else big_font
        dy = -10 if is_sup else 0
        draw.text((cx, y + dy), text, font=f, fill=col or fill)
        bbox = draw.textbbox((cx, y + dy), text, font=f)
        cx = bbox[2] + (2 if is_sup else 1)


def get_subtitle(sec: float) -> str:
    if sec < 2.5:
        return "先畫一個邊長為 a + b（3 + 4 = 7）的大正方形。"
    if sec < 5.5:
        return "在四角放入 4 個全等直角三角形（邊長 3、4、5）。"
    if sec < 7.8:
        return "此時中央傾斜空白正方形，面積剛好就是 c² = 25。"
    if sec < 10.6:
        return "維持總面積不變，將第一塊三角形向右下方平移拼合。"
    if sec < 13.4:
        return "接著平移第二塊三角形，與左下角拼成另一個 3×4 長方形。"
    if sec < 17.2:
        return "剩餘的空白處正好變成邊長 a=3（面積 9）與 b=4（面積 16）兩個正方形！"
    return "平移前後大正方形與三角形面積完全不變，因此證得：a² + b² = c²（9 + 16 = 25）！"


def render_frame(frame_idx: int) -> bytes:
    sec = frame_idx / FPS
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img, "RGBA")

    # Board origin & scale on left side: 7 units = 700 px -> 100 px per unit
    U = 100.0
    OX, OY = 135.0, 175.0

    def pt(u, v):
        return (OX + u * U, OY + v * U)

    # Outer board card
    draw.rounded_rectangle([95, 135, 875, 915], radius=24, fill=BOARD_BG, outline=BOARD_BORDER, width=3)

    # Draw subtle 7x7 grid inside square
    sq_alpha = int(255 * ease_out_cubic(sec / 1.2))
    if sq_alpha > 5:
        # Base 7x7 square outline
        p0 = pt(0, 0)
        p1 = pt(7, 7)
        draw.rectangle([p0[0], p0[1], p1[0], p1[1]], fill=(250, 249, 245, sq_alpha), outline=(40, 55, 71, sq_alpha), width=4)
        for g in range(1, 7):
            gx, _ = pt(g, 0)
            _, gy = pt(0, g)
            draw.line([gx, OY, gx, OY + 7 * U], fill=(228, 224, 214, sq_alpha), width=2)
            draw.line([OX, gy, OX + 7 * U, gy], fill=(228, 224, 214, sq_alpha), width=2)

    # Phase-based highlights for c^2 (4.8..8.3s) and a^2, b^2 (13.4..21.0s)
    if 4.8 <= sec < 8.4:
        c2_fade = ease_out_cubic((sec - 4.8) / 0.7) * (1.0 if sec < 7.8 else 1.0 - (sec - 7.8) / 0.6)
        a_val = int(225 * max(0.0, min(1.0, c2_fade)))
        if a_val > 5:
            poly_c = [pt(3, 0), pt(7, 3), pt(4, 7), pt(0, 4)]
            draw.polygon(poly_c, fill=C2_FILL + (a_val,), outline=C2_STROKE + (min(255, a_val + 30),))
            if a_val > 110:
                draw_formula_line(draw, OX + 265, OY + 315, [("c", False, C2_STROKE), ("2", True, C2_STROKE), (" = 25", False, INK)], big_font=F_LBL, sup_font=F_LBL_SUP)

    if sec >= 13.4:
        ab_fade = ease_out_cubic((sec - 13.4) / 0.9)
        a_val = int(235 * ab_fade)
        # b^2 = 16 (4x4 top-left [0,4]x[0,4])
        draw.rectangle([OX, OY, OX + 4 * U, OY + 4 * U], fill=B2_FILL + (a_val,), outline=B2_STROKE + (255,), width=4)
        for g in range(1, 4):
            draw.line([OX + g * U, OY, OX + g * U, OY + 4 * U], fill=B2_STROKE + (95,), width=2)
            draw.line([OX, OY + g * U, OX + 4 * U, OY + g * U], fill=B2_STROKE + (95,), width=2)

        # a^2 = 9 (3x3 top-right [4,7]x[0,3])
        draw.rectangle([OX + 4 * U, OY, OX + 7 * U, OY + 3 * U], fill=A2_FILL + (a_val,), outline=A2_STROKE + (255,), width=4)
        for g in range(1, 3):
            draw.line([OX + (4 + g) * U, OY, OX + (4 + g) * U, OY + 3 * U], fill=A2_STROKE + (95,), width=2)
            draw.line([OX + 4 * U, OY + g * U, OX + 7 * U, OY + g * U], fill=A2_STROKE + (95,), width=2)

        if ab_fade > 0.35:
            draw_formula_line(draw, OX + 118, OY + 165, [("b", False, B2_STROKE), ("2", True, B2_STROKE), (" = 16", False, INK)], big_font=F_LBL, sup_font=F_LBL_SUP)
            draw_formula_line(draw, OX + 476, OY + 118, [("a", False, A2_STROKE), ("2", True, A2_STROKE), (" = 9", False, INK)], big_font=F_LBL, sup_font=F_LBL_SUP)

    # Triangle definitions in logical coords
    T1 = [(0, 0), (3, 0), (0, 4)]
    T2 = [(3, 0), (7, 0), (7, 3)]
    T3 = [(7, 3), (7, 7), (4, 7)]
    T4 = [(4, 7), (0, 7), (0, 4)]

    # Smooth translations
    p_t1 = ease_in_out_cubic((sec - 7.8) / 2.4) if sec >= 7.8 else 0.0
    p_t2 = ease_in_out_cubic((sec - 10.6) / 2.4) if sec >= 10.6 else 0.0

    shift1 = (4.0 * p_t1, 3.0 * p_t1)
    shift2 = (-3.0 * p_t2, 4.0 * p_t2)

    tri_specs = [
        (T1, shift1, TRI_COLORS[0], 2.2),
        (T2, shift2, TRI_COLORS[1], 2.7),
        (T3, (0.0, 0.0), TRI_COLORS[2], 3.2),
        (T4, (0.0, 0.0), TRI_COLORS[3], 3.7),
    ]

    for verts, (du, dv), col, appear_t in tri_specs:
        if sec < appear_t:
            continue
        alpha = int(238 * ease_out_cubic((sec - appear_t) / 0.55))
        poly = [pt(u + du, v + dv) for (u, v) in verts]
        draw.polygon(poly, fill=col + (alpha,), outline=(255, 255, 255, min(255, alpha + 15)))
        # Crisp dark border
        draw.line(poly + [poly[0]], fill=(20, 32, 46, alpha), width=3)

    # Re-stroke outer 7x7 square crisply on top
    if sq_alpha > 5:
        draw.rectangle([OX, OY, OX + 7 * U, OY + 7 * U], outline=INK, width=4)

    # Edge labels (a=3, b=4) along top/left edges
    if sec >= 1.0:
        if sec < 13.4:
            draw.text((OX + 1.5 * U - 28, OY - 44), "a = 3", font=F_TAG, fill=A2_STROKE)
            draw.text((OX + 5.0 * U - 28, OY - 44), "b = 4", font=F_TAG, fill=B2_STROKE)
            draw.text((OX - 68, OY + 2.0 * U - 14), "b = 4", font=F_TAG, fill=B2_STROKE)
            draw.text((OX - 68, OY + 5.5 * U - 14), "a = 3", font=F_TAG, fill=A2_STROKE)
        else:
            draw.text((OX + 2.0 * U - 28, OY - 44), "b = 4", font=F_TAG, fill=B2_STROKE)
            draw.text((OX + 5.5 * U - 28, OY - 44), "a = 3", font=F_TAG, fill=A2_STROKE)

    # ==================== RIGHT EXPLANATION PANEL ====================
    RX = 940
    # Top badge
    draw.rounded_rectangle([RX, 135, RX + 290, 180], radius=22, fill=(217, 130, 43))
    draw.text((RX + 22, 143), "20 秒幾何視覺證明", font=F_BADGE, fill=(255, 255, 255))

    draw.text((RX, 198), "畢氏定理的切拼奧秘", font=F_TITLE, fill=INK)
    draw.text((RX, 260), "示範直角三角形邊長：a = 3、b = 4、c = 5", font=F_BODY, fill=MUTED)

    # Formula Card
    draw.rounded_rectangle([RX, 320, 1825, 535], radius=20, fill=BOARD_BG, outline=BOARD_BORDER, width=3)
    draw.text((RX + 32, 342), "核心等式（面積守恆）", font=F_TAG, fill=MUTED)

    # Dynamic formula progress
    if sec < 5.2:
        draw_formula_line(draw, RX + 36, 392, [
            ("大正方形面積 = (a + b)", False, INK), ("2", True, INK), (" = 49", False, INK)
        ])
    elif sec < 13.4:
        draw_formula_line(draw, RX + 36, 392, [
            ("白色斜正方形 = c", False, INK), ("2", True, INK), (" = 5", False, C2_STROKE), ("2", True, C2_STROKE), (" = 25", False, C2_STROKE)
        ])
    else:
        draw_formula_line(draw, RX + 36, 386, [
            ("a", False, A2_STROKE), ("2", True, A2_STROKE),
            (" + b", False, B2_STROKE), ("2", True, B2_STROKE),
            (" = c", False, C2_STROKE), ("2", True, C2_STROKE),
            ("   ｜   9 + 16 = 25", False, INK),
        ])
        draw.text((RX + 36, 466), "平移前後 4 個三角形面積未增減，空白面積必然相等！", font=F_BODY, fill=B2_STROKE)

    # Step Checklist Card
    draw.rounded_rectangle([RX, 560, 1825, 915], radius=20, fill=BOARD_BG, outline=BOARD_BORDER, width=3)
    draw.text((RX + 32, 584), "證明步驟導覽", font=F_H2, fill=INK)

    steps = [
        (0.0, "1. 構造邊長 (a+b) 正方形，放入 4 個全等直角三角形"),
        (5.2, "2. 確認重組前空白處為傾斜正方形，面積 = c² = 25"),
        (7.8, "3. 僅靠平移重排三角形（無縮放、無旋轉）"),
        (13.4, "4. 空白處重組為 a² (= 9) ＋ b² (= 16)，證得 a² + b² = c²"),
    ]
    for i, (t_start, label) in enumerate(steps):
        sy = 648 + i * 62
        active = sec >= t_start
        dot_col = (217, 130, 43) if (active and (i == 3 or sec < steps[i + 1][0])) else ((20, 130, 95) if active else (205, 212, 220))
        txt_col = INK if active else (160, 170, 180)
        draw.ellipse([RX + 34, sy + 7, RX + 56, sy + 29], fill=dot_col)
        draw.text((RX + 74, sy), label, font=F_BODY, fill=txt_col)

    # Top Title Bar + Progress Bar
    draw.rectangle([0, 0, W, 86], fill=(20, 32, 46))
    draw.text((95, 22), "畢氏定理切拼證明｜Pythagorean Theorem Visual Proof (a=3, b=4, c=5)", font=F_LBL, fill=(248, 250, 252))
    # Progress bar along top edge bottom
    prog = min(1.0, sec / DURATION)
    draw.rectangle([0, 82, int(W * prog), 88], fill=(245, 158, 11))

    # ==================== BURNED-IN TRADITIONAL CHINESE SUBTITLE BAR ====================
    sub_text = get_subtitle(sec)
    sub_bbox = draw.textbbox((0, 0), sub_text, font=F_SUB)
    sw = sub_bbox[2] - sub_bbox[0]
    pad_x = 42
    sx0 = (W - sw) // 2 - pad_x
    sx1 = (W + sw) // 2 + pad_x
    draw.rounded_rectangle([sx0, 956, sx1, 1034], radius=18, fill=SUB_BG)
    draw.text(((W - sw) // 2, 972), sub_text, font=F_SUB, fill=(255, 250, 235))

    return img.tobytes()


def main():
    wav_path = BASE_DIR / "audio.wav"
    mp4_path = BASE_DIR / "pythagorean.mp4"
    storyboard_path = BASE_DIR / "storyboard.png"

    generate_audio(wav_path)

    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-vcodec", "rawvideo",
        "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-",
        "-i", str(wav_path),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
        "-c:a", "aac", "-b:a", "192k", "-shortest",
        "-movflags", "+faststart",
        str(mp4_path),
    ]
    ffmpeg_log = BASE_DIR / "ffmpeg.log"
    with open(ffmpeg_log, "wb") as lf:
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=lf)
        for i in range(TOTAL_FRAMES):
            proc.stdin.write(render_frame(i))
        proc.stdin.close()
        ret = proc.wait()
    if ret != 0:
        raise RuntimeError(f"FFmpeg failed, check {ffmpeg_log}")
    print(f"Encoded {mp4_path.name}")

    # Verify with ffprobe
    probe = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries",
        "stream=codec_type,codec_name,width,height,r_frame_rate,pix_fmt:format=duration",
        "-of", "default=noprint_wrappers=1", str(mp4_path)
    ], text=True)
    print("ffprobe:\n" + probe)

    # Verify non-silent audio via volumedetect
    vol = subprocess.run(
        ["ffmpeg", "-i", str(mp4_path), "-af", "volumedetect", "-f", "null", "NUL"],
        capture_output=True, text=True
    )
    for line in vol.stderr.splitlines():
        if "mean_volume" in line or "max_volume" in line:
            print("audio:", line.strip())

    # Generate 4x3 storyboard.png (12 evenly spaced frames)
    subprocess.run([
        "ffmpeg", "-y", "-i", str(mp4_path),
        "-vf", f"fps=12/{DURATION},scale=480:270,tile=4x3",
        "-frames:v", "1", str(storyboard_path)
    ], check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    print(f"Generated {storyboard_path.name}")


if __name__ == "__main__":
    main()
