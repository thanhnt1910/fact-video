# Demo dựng lại Tập 28 hướng B bằng engine explainer-video (câu 1–7, 28 giây)

Ba phong cách trên cùng một bộ cảnh: `teded` (giấy cắt, màu nhẹ), `vintage` (cắt dán cổ, viền trắng), `noir` (hồ sơ tối, chỉ chiếc xe và lửa màu đỏ).
Giọng Puck `c2575001` và nền âm thanh `bed.py` lấy từ bản hướng B hiện có. Hình vẽ 100% bằng code, không dùng ảnh AI.

## Chạy lại
Engine (MIT): https://github.com/doorlessai/explainer-video

```bash
git clone --depth 1 https://github.com/doorlessai/explainer-video && cd explainer-video && npm install
cp -r <repo-này>/phong-tuc-short/tap-28-vang-ma/demo-explainer ./demo-tap28
node core/render/render-video.mjs demo-tap28/teded.html --aspect 9:16 --fps 30 --out out/teded.mp4
# ghép giọng và nền: giọng trễ 0,5 giây, cắt 28,3 giây
ffmpeg -i out/teded.mp4 -i voice.mp3 -i bed.wav -filter_complex "[1:a]adelay=500|500,atrim=0:28.3[v];[2:a]atrim=0:28.3[b];[v][b]amix=inputs=2:normalize=0,afade=t=out:st=27.4:d=0.9[a]" -map 0:v -map "[a]" -c:v libx264 -crf 24 -pix_fmt yuv420p -c:a aac -t 28.3 tap28_demo_teded.mp4
```

Ghi chú: phụ đề lấy từ mốc từ `asr.json`; ba từ nhận dạng nghe nhầm (bèn, trần, cõi) đã sửa theo lời kể trong `scenes.js` (`FIX`).
