#!/usr/bin/env python3
"""遮掉玻片截圖上會洩答案的標註，只遮明確的東西：
  1. 純藍／純綠的註記線、圈與文字（H&E 不會出現這種顏色）
  2. 鮮紅色的手寫字與圈（--red）
  3. 白底方塊裡的黑字標籤（ExpertPath 那種 label）
  4. 黑色細字與黑框（--dark，只對 D43 共筆裡直接打在圖上的黑字開，逐張看過）
用法: python3 -I mask.py <in> <out> [--report] [--red] [--dark]
2026-11-19：加上 --dark（D43 心血管、肝膽共筆的黑字標籤與黑框）。
"""
import sys, cv2, numpy as np


def stroke_mask(bgr, red=False):
    b, g, r = [bgr[:, :, i].astype(np.int16) for i in range(3)]
    s = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)[:, :, 1].astype(np.int16)
    m = (b - r > 55) & (b - g > 55) & (s > 110)          # 藍
    m |= (g - r > 45) & (g - b > 45) & (s > 90)          # 綠
    m |= (g - r > 20) & (g - b > 30) & (s > 70)          # 淡綠圈（D43 共筆）
    if red:
        m |= (r - g > 80) & (r - b > 60) & (s > 125) & (b < 200)
    return m.astype(np.uint8) * 255


def dark_mask(bgr):
    """近黑、無彩度的細筆畫（打在圖上的黑字、黑框、黑箭頭）。"""
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    v, s = hsv[:, :, 2].astype(np.int16), hsv[:, :, 1].astype(np.int16)
    m = ((v < 160) & (s < 60)).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((2, 2), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    h, w = m.shape
    for i in range(1, n):
        x, y, bw, bh, a = st[i]
        if a < 6:
            continue
        fill = a / float(bw * bh)
        if fill > 0.6 and a > 400:      # 大塊實心深色＝組織或色塊，不是字
            continue
        keep[lab == i] = 255
    return keep


def label_boxes(bgr):
    h, w = bgr.shape[:2]
    hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
    v, s = hsv[:, :, 2].astype(np.int16), hsv[:, :, 1].astype(np.int16)
    g = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    white = ((v > 232) & (s < 28)).astype(np.uint8)
    white = cv2.morphologyEx(white, cv2.MORPH_CLOSE,
                             cv2.getStructuringElement(cv2.MORPH_RECT, (9, 9)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(white, 8)
    out = np.zeros((h, w), np.uint8)
    for i in range(1, n):
        x, y, bw, bh, a = st[i]
        if not (0.0008 * h * w < a < 0.10 * h * w):
            continue
        if bw < 1.6 * bh or bh > 0.10 * h or bw > 0.75 * w:
            continue
        if a < 0.72 * bw * bh:
            continue
        sub = g[y:y + bh, x:x + bw]
        dark = float((sub < 140).mean())
        if 0.02 < dark < 0.55:
            out[y:y + bh, x:x + bw] = 255
    return out


def annot_mask(bgr, red=True, text=True, dark=False):
    m = stroke_mask(bgr, red)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    h, w = m.shape
    for i in range(1, n):
        x, y, bw, bh, a = st[i]
        if a < 40:
            continue
        edge = (x <= 2 or y <= 2 or x + bw >= w - 2 or y + bh >= h - 2)
        if edge and (bw < 0.04 * w or bh < 0.04 * h):
            continue
        keep[lab == i] = 255
        if (not edge) and bw > 3.5 * bh and bh < 0.09 * h and 0.08 * w < bw < 0.8 * w:
            keep[y:y + bh, x:x + bw] = 255
    if text:
        keep |= label_boxes(bgr)
    if dark:
        keep |= dark_mask(bgr)
    return keep


def process(path, outpath, report=False, red=True, text=True, dark=False):
    bgr = cv2.imread(path)
    m = annot_mask(bgr, red, text, dark)
    frac = float((m > 0).sum()) / (m.shape[0] * m.shape[1])
    if frac == 0:
        if report:
            print(f"{path}: none")
        return 0.0
    md = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)), iterations=1)
    fix = cv2.inpaint(bgr, md, 4, cv2.INPAINT_TELEA)
    soft = np.clip(cv2.GaussianBlur(md.astype(np.float32) / 255., (0, 0), 2.) * 1.8, 0, 1)[:, :, None]
    out = (bgr.astype(np.float32) * (1 - soft) + fix.astype(np.float32) * soft).astype(np.uint8)
    cv2.imwrite(outpath, out, [cv2.IMWRITE_JPEG_QUALITY, 85])
    if report:
        print(f"{path}: masked {frac*100:.3f}% -> {outpath}")
    return frac


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    process(a[0], a[1], "--report" in sys.argv, "--red" in sys.argv, True, "--dark" in sys.argv)
