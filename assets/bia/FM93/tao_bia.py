"""Ảnh bìa Facebook FM 93MHz: python assets/bia/FM93/tao_bia.py -> bia-facebook.jpg (1920x1080)
Máy tính chỉ hiện dải giữa (tỉ lệ 2,7:1, y 185-895), điện thoại hiện cả ảnh; chữ nằm trọn trong dải giữa, tránh góc trái dưới (ảnh đại diện)."""
import math
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
R = Path(__file__).resolve().parents[3]
W, H, K = 1920, 1080, 2
VANG, KEM = (226, 190, 128), (244, 234, 214)
F = lambda s: ImageFont.truetype(str(R / "assets/fonts/BeVietnamPro-ExtraBoldItalic.ttf"), s)


def main():
    im = Image.open(R / "assets/anh_2d/XN1/005.jpg").convert("RGB").resize((W, round(W * 768 / 1344)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    dy = 290                                            # hạ xóm trọ xuống, kéo dài trời lên trên
    nen = np.zeros((H, W, 3), np.float32)
    nen[dy:] = a[:H - dy]
    nen[:dy] = a[:6].mean(axis=(0, 1))
    m = np.clip((np.arange(H) - dy) / 120, 0, 1)[:, None, None]
    nen = nen * m + a[:6].mean(axis=(0, 1)) * (1 - m)
    xam = nen.mean(2, keepdims=True)
    lanh = np.clip((nen[..., 2:] - nen[..., :1]) / 60, 0, 1)      # chỗ xanh ngả về xanh rêu của ảnh đại diện, chỗ đèn giữ vàng
    nen = nen * (1 - .55 * lanh) + (xam * np.array([.72, 1.12, 1.12]) + np.array([2, 10, 12])) * .55 * lanh
    yy, xx = np.mgrid[0:H, 0:W]
    nen *= (1 - .45 * np.clip(((xx / W - .5) ** 2 * 1.6 + (yy / H - .5) ** 2) * 1.8, 0, 1))[..., None]
    im = Image.fromarray(np.clip(nen, 0, 255).astype(np.uint8)).resize((W * K, H * K), Image.LANCZOS).convert("RGBA")
    lop = Image.new("RGBA", im.size)
    d = ImageDraw.Draw(lop)
    s = lambda *v: [x * K for x in v]
    f1, f2 = F(150 * K), F(46 * K)
    ten, phu = "FM 93MHz", "Chuyện đời kể lúc đêm muộn"
    w1 = d.textlength(ten, font=f1) / K
    x0 = (W - (150 + 50 + w1)) / 2                      # micro + chữ, cả cụm nằm giữa
    cx, cy = x0 + 75, 385
    d.rounded_rectangle(s(cx - 34, cy - 78, cx + 34, cy + 38), 34 * K, fill=VANG)
    for i in range(4):
        d.line(s(cx - 20, cy - 44 + i * 19, cx + 20, cy - 44 + i * 19), fill=(24, 46, 52), width=5 * K)
    d.arc(s(cx - 56, cy - 50, cx + 56, cy + 62), 0, 180, fill=VANG, width=8 * K)
    d.line(s(cx, cy + 60, cx, cy + 92), fill=VANG, width=8 * K)
    d.line(s(cx - 36, cy + 94, cx + 36, cy + 94), fill=VANG, width=9 * K)
    for r in (62, 86):
        d.arc(s(cx - r, cy - 60 - r, cx + r, cy - 60 + r), 222, 318, fill=VANG, width=7 * K)
    d.text(((x0 + 200) * K, 392 * K), ten, font=f1, fill=KEM, anchor="lm")
    d.text((W / 2 * K, 532 * K), phu, font=f2, fill=VANG, anchor="mm")
    b = lop.getchannel("A").getbbox()
    print("khung chữ", [round(v / K) for v in b])
    assert b[0] / K > 330 and b[2] / K < W - 330 and b[1] / K > 200 and b[3] / K < 880
    bong = Image.new("RGBA", im.size, (4, 14, 18, 255))
    bong.putalpha(lop.getchannel("A").filter(ImageFilter.GaussianBlur(14 * K)).point(lambda v: min(255, int(v * .9))))
    im = Image.alpha_composite(Image.alpha_composite(im, bong), lop).convert("RGB").resize((W, H), Image.LANCZOS)
    o = Path(__file__).parent
    im.save(o / "bia-facebook.jpg", quality=95)
    return im


if __name__ == "__main__":
    main()
