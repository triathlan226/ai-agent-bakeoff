# -*- coding: utf-8 -*-
"""任務 8：20 秒看懂畢氏定理（a=3, b=4, c=5 切拼證明）
Pillow 逐格繪製（2 倍超取樣抗鋸齒）→ rawvideo 管線送入 FFmpeg (H.264 yuv420p)
numpy 合成配樂與音效 → AAC，最後產生 4x3 分鏡檢查圖。
"""
import math, subprocess, wave, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, FPS, DUR = 1920, 1080, 30, 21.0
SS = 2                                   # 超取樣倍率
NF = int(DUR * FPS)

FB = r"C:\Windows\Fonts\msjhbd.ttc"; FR = r"C:\Windows\Fonts\msjh.ttc"
_fc = {}
def font(size, bold=True):
    k = (size, bold)
    if k not in _fc: _fc[k] = ImageFont.truetype(FB if bold else FR, size * SS)
    return _fc[k]

BG = (15, 23, 42); INK = (241, 236, 226); DIM = (148, 160, 178); GRID = (40, 52, 74)
COL = {"A": (242, 118, 107), "B": (244, 185, 66), "C": (63, 184, 175), "D": (91, 141, 239)}
CSQ = (255, 236, 160); ASQ = (63, 184, 175); BSQ = (244, 185, 66)

U = 96; X0, Y0 = 200, 150                # 一單位 = 96px；大正方形左上角
a, b, c = 3, 4, 5

# 三角形（單位座標，y 向下），以及純平移的位移量
TRI = {
    "A": [(0, 0), (3, 0), (0, 4)],
    "B": [(7, 0), (7, 3), (3, 0)],
    "C": [(7, 7), (4, 7), (7, 3)],
    "D": [(0, 7), (0, 4), (4, 7)],
}
SHIFT = {"A": (0, 3), "B": (0, 0), "C": (-4, 0), "D": (3, -4)}
MOVE = {"D": (7.6, 9.5), "A": (9.5, 11.0), "C": (11.0, 12.6)}   # 平移順序 D→A→C：路徑互不重疊
APPEAR = {"A": 3.0, "B": 3.35, "C": 3.7, "D": 4.05}

ease = lambda x: 0.5 - 0.5 * math.cos(math.pi * max(0, min(1, x)))
def prog(t, t0, t1): return ease((t - t0) / (t1 - t0))
def P(x, y): return ((X0 + x * U) * SS, (Y0 + y * U) * SS)
def mix(c1, c2, k): return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))

SUBS = [
    (0.0, 2.6, "20 秒看懂：畢氏定理的切拼證明"),
    (2.6, 5.0, "邊長 a＋b 的大正方形裡，放進 4 個全等直角三角形"),
    (5.0, 7.5, "以 a＝3、b＝4、c＝5 為例：中間留下傾斜正方形 c²"),
    (7.5, 12.8, "只平移三角形、不改變大小，空白的總面積保持不變"),
    (12.8, 16.4, "空白變成兩個正方形：a²＝9 與 b²＝16"),
    (16.4, 21.0, "同一塊空白兩種拼法，所以 a² ＋ b² ＝ c²"),
]

def text_c(d, xy, s, f, fill, anchor="mm"):
    d.text((xy[0] * SS, xy[1] * SS), s, font=f, fill=fill, anchor=anchor)

def draw_frame(t):
    img = Image.new("RGB", (W * SS, H * SS), BG)
    d = ImageDraw.Draw(img, "RGBA")
    # ---------- 片頭標題卡（0～2.6 秒，淡出到主畫面；不經過黑畫面） ----------
    title_k = 1 - prog(t, 1.8, 2.25)
    scene_k = prog(t, 2.3, 2.8)
    if scene_k > 0:
        draw_scene(d, t, scene_k)
    if title_k > 0:
        ov = Image.new("RGBA", img.size, BG + (int(255 * title_k),))
        img.paste(ov, (0, 0), ov)
        d = ImageDraw.Draw(img, "RGBA")
        k = prog(t, 0.0, 0.8) * title_k
        al = int(255 * k)
        text_c(d, (W / 2, 400), "畢氏定理", font(120), INK + (al,))
        text_c(d, (W / 2, 540), "a² ＋ b² ＝ c²", font(88), CSQ + (al,))
        text_c(d, (W / 2, 650), "用 4 個三角形的切拼，20 秒看懂", font(44, False), DIM + (al,))
        # 標題卡上的小三角形裝飾
        for i, key in enumerate("ABCD"):
            cx = W / 2 - 150 + i * 100; cy = 760
            pts = [((cx - 30) * SS, (cy + 22) * SS), ((cx + 30) * SS, (cy + 22) * SS), ((cx - 30) * SS, (cy - 22) * SS)]
            d.polygon(pts, fill=COL[key] + (al,))
    # ---------- 字幕（燒入） ----------
    for s0, s1, s in SUBS:
        if s0 <= t < s1 or (s1 == DUR and t >= s0):
            k = min(prog(t, s0, s0 + 0.3), 1 - prog(t, s1 - 0.25, s1)) if s1 != DUR else prog(t, s0, s0 + 0.3)
            if s0 == 0.0: k = prog(t, 0.0, 0.4) * (1 - prog(t, s1 - 0.25, s1))
            f = font(46)
            tw = d.textlength(s, font=f) / SS
            bx0, bx1 = W / 2 - tw / 2 - 34, W / 2 + tw / 2 + 34
            d.rounded_rectangle([bx0 * SS, 930 * SS, bx1 * SS, 1018 * SS], radius=18 * SS, fill=(0, 0, 0, int(165 * k)))
            text_c(d, (W / 2, 974), s, f, (255, 255, 255, int(255 * k)))
    return img.resize((W, H), Image.BOX)

def draw_scene(d, t, k):
    al = int(255 * k)
    # 右側標題
    text_c(d, (1500, 140), "畢氏定理｜切拼證明", font(40), INK + (al,))
    text_c(d, (1500, 192), "以 a＝3、b＝4、c＝5 為例", font(30, False), DIM + (al,))
    # 大正方形底與格線
    d.rectangle([*P(0, 0), *P(7, 7)], fill=(22, 32, 56, al))
    for i in range(1, 7):
        d.line([P(i, 0), P(i, 7)], fill=GRID + (al,), width=2 * SS // 2)
        d.line([P(0, i), P(7, i)], fill=GRID + (al,), width=2 * SS // 2)
    # c² 傾斜正方形高亮（配置一）
    cs = prog(t, 5.0, 5.8) * (1 - prog(t, 7.6, 8.4))
    if cs > 0:
        d.polygon([P(3, 0), P(7, 3), P(4, 7), P(0, 4)], fill=CSQ + (int(90 * cs * k),), outline=CSQ + (int(255 * cs * k),), width=4 * SS)
        text_c(d, (X0 + 3.5 * U, Y0 + 3.5 * U), "c² ＝ 25", font(56), CSQ + (int(255 * cs * k),))
    # a²、b² 高亮（配置二）
    ab = prog(t, 12.8, 13.8)
    if ab > 0:
        d.rectangle([*P(0, 0), *P(3, 3)], fill=ASQ + (int(85 * ab),), outline=ASQ + (int(255 * ab),), width=4 * SS)
        d.rectangle([*P(3, 3), *P(7, 7)], fill=BSQ + (int(85 * ab),), outline=BSQ + (int(255 * ab),), width=4 * SS)
        text_c(d, (X0 + 1.5 * U, Y0 + 1.5 * U), "a²＝9", font(46), ASQ + (int(255 * ab),))
        text_c(d, (X0 + 5 * U, Y0 + 5 * U), "b²＝16", font(52), BSQ + (int(255 * ab),))
    # 四個三角形
    for key in "BACD":
        ap = prog(t, APPEAR[key], APPEAR[key] + 0.45)
        if ap <= 0: continue
        sx, sy = SHIFT[key]
        m = prog(t, *MOVE[key]) if key in MOVE else 0
        ox, oy = sx * m, sy * m
        pts = TRI[key]
        cx = sum(p[0] for p in pts) / 3 + ox; cy = sum(p[1] for p in pts) / 3 + oy
        sc = 0.6 + 0.4 * ap                                    # 出場時由中心放大
        poly = [P(cx + (px + ox - cx) * sc, cy + (py + oy - cy) * sc) for px, py in pts]
        moving = key in MOVE and 0 < m < 1
        fill = COL[key] + (int(235 * ap * k),)
        if moving:  # 移動中的陰影
            sh = [(x + 10 * SS, y + 12 * SS) for x, y in poly]
            d.polygon(sh, fill=(0, 0, 0, 70))
        d.polygon(poly, fill=fill, outline=(255, 255, 255, int(200 * ap * k)), width=3 * SS)
    # 大正方形外框
    d.rectangle([*P(0, 0), *P(7, 7)], outline=INK + (al,), width=4 * SS)
    # 邊長標示：上邊 a、b；左邊 b、a
    lk = prog(t, 4.4, 5.0) * k
    if lk > 0:
        L = int(255 * lk)
        for (x0, x1, s, col) in [(0, 3, "a", ASQ), (3, 7, "b", BSQ)]:
            d.line([P(x0 + 0.05, -0.28), P(x1 - 0.05, -0.28)], fill=col + (L,), width=3 * SS)
            text_c(d, (X0 + (x0 + x1) / 2 * U, Y0 - 0.55 * U), s, font(40), col + (L,))
        lab = [(0, 4, "b", BSQ), (4, 7, "a", ASQ)] if t < 10.25 else [(0, 3, "a", ASQ), (3, 7, "b", BSQ)]
        for (y0, y1, s, col) in lab:
            d.line([P(-0.28, y0 + 0.05), P(-0.28, y1 - 0.05)], fill=col + (L,), width=3 * SS)
            text_c(d, (X0 - 0.6 * U, Y0 + (y0 + y1) / 2 * U), s, font(40), col + (L,))
        text_c(d, (X0 + 3.5 * U, Y0 + 7.45 * U), "大正方形邊長 a＋b＝7", font(30, False), DIM + (L,))
        # 三角形 A 的斜邊 c 標示（配置一）
        ck = lk * (1 - prog(t, 7.4, 7.8))
        if ck > 0:
            text_c(d, (X0 + 1.25 * U, Y0 + 1.55 * U), "c", font(40), (255, 255, 255, int(255 * ck)))
    # ---------- 右側公式區（與畫面同步） ----------
    rx = 1500
    def row(y, s, f, col, t0, t1=None, fade=0.4):
        kk = prog(t, t0, t0 + fade) * (1 - (prog(t, t1, t1 + 0.3) if t1 else 0)) * k
        if kk > 0: text_c(d, (rx, y), s, f, col + (int(255 * kk),))
    row(330, "大正方形面積 ＝ (a＋b)²", font(42, False), INK, 2.8, 16.2)
    row(400, "＝ 4 個三角形 ＋ 空白", font(42, False), INK, 3.6, 16.2)
    row(500, "配置一：空白 ＝ c²", font(48), CSQ, 5.2, 16.2)
    row(570, "4 × ½ab ＋ c² ＝ 24 ＋ 25 ＝ 49", font(34, False), DIM, 6.0, 16.2)
    row(680, "配置二：空白 ＝ a² ＋ b²", font(48), BSQ, 13.0, 16.2)
    row(750, "4 × ½ab ＋ a² ＋ b² ＝ 24 ＋ 9 ＋ 16 ＝ 49", font(34, False), DIM, 13.6, 16.2)
    # 結論：大公式
    fk = prog(t, 16.4, 17.2) * k
    if fk > 0:
        F = int(255 * fk)
        text_c(d, (rx, 360), "兩種配置的空白相等", font(44), INK + (F,))
        d.rounded_rectangle([(rx - 330) * SS, 430 * SS, (rx + 330) * SS, 600 * SS], radius=26 * SS, fill=(255, 236, 160, int(30 * fk)), outline=CSQ + (F,), width=4 * SS)
        text_c(d, (rx, 515), "a² ＋ b² ＝ c²", font(92), CSQ + (F,))
        nk = prog(t, 17.6, 18.3) * k
        if nk > 0:
            N_ = int(255 * nk)
            text_c(d, (rx, 680), "3² ＋ 4² ＝ 5²", font(60), INK + (N_,))
            text_c(d, (rx, 760), "9 ＋ 16 ＝ 25", font(52), ASQ + (N_,))

# ---------------- 配樂與音效（numpy 合成） ----------------
def synth_audio(path):
    sr = 44100; n = int(sr * DUR); tt = np.arange(n) / sr
    out = np.zeros(n)
    def note_hz(m): return 440 * 2 ** ((m - 69) / 12)
    # 柔和和弦鋪底：C – Am – F – G – C（每段約 4.2 秒）
    chords = [[60, 64, 67], [57, 60, 64], [53, 57, 60], [55, 59, 62], [60, 64, 67, 72]]
    seg = DUR / len(chords)
    for i, ch in enumerate(chords):
        s0, s1 = int(i * seg * sr), int(min(DUR, (i + 1) * seg + 0.4) * sr)
        ts = np.arange(s1 - s0) / sr; L = len(ts)
        env = np.minimum(1, ts / 0.6) * np.minimum(1, (L / sr - ts) / 0.6)
        for m in ch:
            f = note_hz(m - 12)
            out[s0:s1] += 0.05 * env * (np.sin(2 * np.pi * f * ts) + 0.35 * np.sin(2 * np.pi * 2 * f * ts + 0.3))
    # 低音脈動
    for beat in np.arange(2.6, DUR - 0.3, 0.5):
        s0 = int(beat * sr); L = int(0.25 * sr); ts = np.arange(L) / sr
        i = min(len(chords) - 1, int(beat / seg)); f = note_hz(chords[i][0] - 24)
        out[s0:s0 + L] += 0.07 * np.exp(-ts * 14) * np.sin(2 * np.pi * f * ts)
    def pluck(t0, m, vol=0.22, dec=6):
        s0 = int(t0 * sr); L = int(0.9 * sr); ts = np.arange(L) / sr; f = note_hz(m)
        w = vol * np.exp(-ts * dec) * (np.sin(2 * np.pi * f * ts) + 0.4 * np.sin(2 * np.pi * 2 * f * ts) + 0.15 * np.sin(2 * np.pi * 3 * f * ts))
        e = min(n, s0 + L); out[s0:e] += w[:e - s0]
    def whoosh(t0, t1, vol=0.12):
        s0, s1 = int(t0 * sr), int(t1 * sr); L = s1 - s0
        noise = np.random.default_rng(int(t0 * 100)).standard_normal(L)
        k = np.ones(40) / 40; noise = np.convolve(noise, k, mode="same")   # 低通
        env = np.sin(np.pi * np.arange(L) / L) ** 2
        out[s0:s1] += vol * 4 * env * noise
    # 三角形出場：上行撥弦
    for key, m in zip("ABCD", [72, 76, 79, 84]): pluck(APPEAR[key], m)
    pluck(5.0, 88, 0.18); pluck(5.12, 91, 0.15)                 # c² 出現
    for key in "DAC": whoosh(*MOVE[key]); pluck(MOVE[key][1] - 0.05, 67, 0.2, 9)  # 平移與落定
    pluck(12.9, 76, 0.2); pluck(13.1, 79, 0.2)                 # a²、b²
    for i, m in enumerate([72, 76, 79, 84, 88]): pluck(16.4 + i * 0.12, m, 0.2, 4)  # 結論琶音
    pluck(17.7, 84, 0.18, 3); pluck(17.7, 91, 0.12, 3)
    # 收尾淡出（音量，不影響畫面）
    fade = np.ones(n); fl = int(1.2 * sr); fade[-fl:] = np.linspace(1, 0.15, fl)
    out *= fade
    out = out / max(1e-9, np.max(np.abs(out))) * 0.85
    st = np.stack([out, np.roll(out, 220) * 0.95], axis=1)
    pcm = (st * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())

if __name__ == "__main__":
    wav = HERE / "soundtrack.wav"; synth_audio(wav); print("audio ok")
    out = HERE / "pythagorean.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", str(wav), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(NF):
        p.stdin.write(draw_frame(i / FPS).tobytes())
        if i % 60 == 0: print("frame", i, flush=True)
    p.stdin.close(); p.wait(); print("video ok", p.returncode)
