"""D43 共筆直接打在圖上的灰黑色中文字：找出字塊的外框整塊 inpaint（逐張看過才用）。"""
import cv2, numpy as np, sys
def run(src, dst):
    im = cv2.imread(src); hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    m = ((hsv[:,:,1] < 60) & (hsv[:,:,2] < 170)).astype(np.uint8) * 255
    blob = cv2.dilate(m, np.ones((15, 15), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(blob, 8)
    out = np.zeros_like(m); h, w = m.shape
    for i in range(1, n):
        x, y, bw, bh, a = st[i]
        if bh < 0.12 * h and bw < 0.45 * w and (m[y:y+bh, x:x+bw] > 0).sum() > 25:
            out[max(0,y-3):y+bh+3, max(0,x-3):x+bw+3] = 255
    fix = cv2.inpaint(im, out, 6, cv2.INPAINT_TELEA)
    cv2.imwrite(dst, fix, [cv2.IMWRITE_JPEG_QUALITY, 85])
    return float((out > 0).mean())
if __name__ == "__main__":
    print(run(sys.argv[1], sys.argv[2]))
