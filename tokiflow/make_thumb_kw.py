"""Thumbnail kawaii 1280x720: python make_thumb_kw.py <config.json> <out.jpg> [số lớn] [chữ phụ]"""
import sys
cfg, out = sys.argv[1], sys.argv[2]
big = sys.argv[3] if len(sys.argv) > 3 else "30:00"
sub = sys.argv[4] if len(sys.argv) > 4 else "集中タイマー"
sys.argv = ["render_kw.py", cfg]
import render_kw as R
from PIL import Image, ImageDraw
c = R.background(2.0)
d = R.glyph(big, R.font(330), (255, 255, 255), R.BROWN, 18)
R.put(c, d, 960, 330)
R.put(c, R.glyph(sub, R.font(110), (255, 255, 255), R.BROWN, 12), 960, 560)
tag = R.glyph("終了チャイム", R.font(56), (255, 255, 255), R.BROWN, 6, shadow=False)
ov = Image.new("RGBA", c.size, (0, 0, 0, 0))
ImageDraw.Draw(ov).rounded_rectangle([960 - tag.width / 2 - 30, 690, 960 + tag.width / 2 + 30, 780], 45, fill=(255, 200, 210, 235), outline=R.BROWN + (255,), width=6)
c.alpha_composite(ov); R.put(c, tag, 960, 735)
c.alpha_composite(R.ICON, (50, 22))
c.convert("RGB").resize((1280, 720), Image.LANCZOS).save(out, quality=92)
