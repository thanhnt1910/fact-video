Dựng tập 25 hướng B bằng HyperFrames 0.10.46.
Cần: node 22+, ffmpeg, chrome; trong thư mục dự án có gsap.min.js, assets/voice.mp3 (c2574001).
1. python3 build.py ../../assets/asr_tq/mpt25b.json  (sinh index.html + timing.json)
2. python3 bed.py  (sinh assets/bed.wav)
3. npx hyperframes@0.10.46 render -o out.mp4
