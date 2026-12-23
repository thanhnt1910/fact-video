"""Tranh đoạn thử tập 1 "Xóm Nợ" (mở đầu + giới thiệu) -> XN1_anh.json. Chạy: python ke-hoach/nhan-vat/tao_XN1.py"""
import json
from pathlib import Path

TUNG = ("Tung, a slim tanned Vietnamese man aged 27, short messy black hair, clean-shaven, thin face with tired dark eyes, "
        "wearing a faded navy blue zip jacket over a plain grey t-shirt, dark trousers and rubber sandals")
STYLE = ("Modern 2D graphic novel illustration, confident dark ink outlines, flat colours with soft cel shading, "
         "realistic adult proportions, cinematic lighting, deep blue night shadows contrasted with warm amber light, "
         "contemporary working-class neighbourhood in Hanoi, Vietnam, quiet melancholic mood, plain unmarked surfaces, "
         "single full-frame picture, full-bleed")
XOM = ("a narrow alley of low single-storey rented rooms with corrugated metal roofs, peeling yellow plaster walls, "
       "metal doors, tangled overhead electric cables, potted plants and laundry lines")
ONE = "exactly ONE man only, no second figure"
CANH = {
    "001": f"Wide shot at night of {XOM}. Every door is dark except one open doorway glowing warm amber. Empty alley, completely empty of people, wet concrete reflecting the light",
    "002": f"Medium-wide shot at night. {TUNG}. He sits hunched on the low concrete doorstep of his small rented room, looking down at a thin stack of plain blue-green paper banknotes held in both hands. Warm light from the open doorway behind him, dark alley around. {ONE}",
    "003": f"Close-up portrait at night, slightly low angle. {TUNG}. He looks down with a worried, exhausted face, half lit by warm doorway light and half in blue shadow, blurred dark alley behind him. {ONE}",
    "004": "Close still life at night on a concrete doorstep: a white ceramic bowl of instant noodles gone cold with a pair of wooden chopsticks resting across it, and beside it a black smartphone lying face up with a dark blank screen, warm light from one side, deep blue shadows, completely empty, absolutely no people",
    "005": f"High aerial view at night over {XOM}, dozens of small roofs packed together, a few scattered windows glowing amber, the city skyline faint and hazy far away, dark blue sky filling the upper third, completely empty, absolutely no people",
    "006": f"Eye-level view at night from the alley toward one small rented room at the dead end. An old worn motorbike with a square delivery box on its rear rack is parked by the open door, warm amber light spills out on the ground. {TUNG}, seen small in the doorway, sitting on the step with his head lowered. {ONE}",
}
items = []
for k, c in CANH.items():
    items.append({"key": k, "prompt": f"{c}. {STYLE}", "nv": ["tung"] if "Tung" in c else []})
    if k in ("002", "003", "006"):        # cảnh có nhân vật: vẽ thêm bản B (số + 100) để chọn
        items.append({"key": f"{int(k) + 100:03d}", "prompt": f"{c}. {STYLE}", "nv": ["tung"]})
out = Path(__file__).with_name("XN1_anh.json")
out.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(items), "ảnh, dài nhất", max(len(i["prompt"]) for i in items), "ký tự:", ",".join(i["key"] for i in items))
