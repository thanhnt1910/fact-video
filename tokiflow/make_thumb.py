"""Thumbnail 1280x720: python make_thumb.py <config.json> <out.jpg> <chữ lớn> [chữ phụ] [nhãn]"""
import sys
cfg, out, big_t = sys.argv[1], sys.argv[2], sys.argv[3]
sub_t = sys.argv[4] if len(sys.argv) > 4 else "集中タイマー"
tag_t = sys.argv[5] if len(sys.argv) > 5 else "終了チャイム付き"
sys.argv = ["render2.py", cfg]
import render2 as R
from PIL import Image, ImageDraw
c = R.background(0, 0.0)
gl = R.HL or (40, 160, 255)
R.put(c, R.glow_text(big_t, R.font("Bold", 330), (255, 255, 255), gl, 24, 1.3), 960, 420)
R.put(c, R.glow_text(sub_t, R.font("Bold", 120), (255, 255, 255), gl, 14, 1.0), 960, 640)
tag = R.glow_text(tag_t, R.font("Bold", 60), (255, 236, 214), (120, 60, 20), 8, 0.6)
l, t, r, b = R.font("Bold", 60).getbbox(tag_t)
ov = Image.new("RGBA", c.size, (0, 0, 0, 0))
ImageDraw.Draw(ov).rounded_rectangle([960 - (r - l) / 2 - 50, 770, 960 + (r - l) / 2 + 50, 870], 50, fill=(30, 22, 40, 200), outline=(255, 180, 120, 230), width=4)
c.alpha_composite(ov); R.put(c, tag, 960, 820)
if R.ICON is not None: c.alpha_composite(R.ICON, (88, 21))
R.put(c, R.LOGO, 270 + R.LOGO.width / 2 - 24, 96)
c.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)
