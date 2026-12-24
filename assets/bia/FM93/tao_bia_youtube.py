"""Ảnh bìa kênh YouTube FM 93MHz: python assets/bia/FM93/tao_bia_youtube.py -> bia-youtube.jpg (2560x1440)
Mọi thiết bị đều hiện vùng giữa 1546x423; máy tính hiện dải 2560x423; tivi hiện cả ảnh. Chữ và micro nằm trọn trong vùng giữa.
Tọa độ trong mã theo khung 1920x1080 (vùng giữa: x 381-1539, y 382-698)."""
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
R = Path(__file__).resolve().parents[3]
W, H, K = 1920, 1080, 2


def chu():
    """Lớp chữ + micro (cùng kiểu ảnh đại diện) dựng bằng trình duyệt, nền trong suốt."""
    o = Path(__file__).parent
    fw = (R / "assets/fonts").as_uri()
    font = "".join(f"@font-face{{font-family:B;font-weight:{w};src:url({fw}/be-vietnam-pro-{s}-{w}-normal.woff2);unicode-range:{u}}}"
                   for w in (700, 800) for s, u in (("latin", "U+0-FF"), ("latin-ext", "U+100-19F,U+1B1-2FF"), ("vietnamese", "U+102-103,U+110-111,U+1A0-1A1,U+1AF-1B0,U+300-323,U+1EA0-1EF9")))
    html = f"""<meta charset=utf-8><style>{font}body{{margin:0;width:{W}px;height:{H}px;font-family:B;color:#dcbd8c;position:relative}}
.c{{position:absolute;top:402px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:34px}}svg{{height:236px}}
h1{{font-size:138px;font-weight:800;margin:0;line-height:1;letter-spacing:1px}}p{{font-size:44px;font-weight:700;margin:20px 0 0 5px;color:#f4ead6}}</style>
<div class=c>{(o / "micro.svg").read_text(encoding="utf-8")}<div><h1>FM 93 MHz</h1><p>Chuyện đời kể lúc đêm muộn</p></div></div>"""
    tam = R / "output" / "_bia_fm93_yt"
    tam.mkdir(parents=True, exist_ok=True)
    (tam / "a.html").write_text(html, encoding="utf-8")
    js = ("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:%d,height:%d},deviceScaleFactor:%d});"
          "await p.goto('%s');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:'%s',omitBackground:true});await b.close()})()"
          % (W, H, K, (tam / "a.html").as_uri(), tam / "chu.png"))
    subprocess.run(["node", "-e", js], check=True)
    return tam / "chu.png"


def main():
    im = Image.open(R / "assets/anh_2d/XN1/005.jpg").convert("RGB").resize((W, round(W * 768 / 1344)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    dy = 215                                            # hạ xóm trọ xuống, kéo dài trời lên trên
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
    lop = Image.open(chu()).convert("RGBA")
    b = lop.getchannel("A").getbbox()
    print("khung chữ", [round(v / K) for v in b])
    assert b[0] / K > 391 and b[2] / K < 1529 and b[1] / K > 390 and b[3] / K < 690
    bong = Image.new("RGBA", im.size, (4, 14, 18, 255))
    bong.putalpha(lop.getchannel("A").filter(ImageFilter.GaussianBlur(14 * K)).point(lambda v: min(255, int(v * .9))))
    im = Image.alpha_composite(Image.alpha_composite(im, bong), lop).convert("RGB").resize((2560, 1440), Image.LANCZOS)
    o = Path(__file__).parent
    im.save(o / "bia-youtube.jpg", quality=95)
    return im


if __name__ == "__main__":
    main()
