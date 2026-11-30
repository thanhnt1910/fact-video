# Nhạc nền tự tổng hợp cho tập hỏi đáp và trộn vào video (nhạc hạ khi có lời). Chạy: HD=hd1 python nhac_hd.py video_vao.mp4 video_ra.mp4
import json,sys,os,subprocess
sys.path.insert(0,os.path.dirname(__file__))
import sfx
MA=os.environ.get('HD','hd1');C=json.load(open(f'ke-hoach/hoi-dap/{MA}.json'));T=json.load(open(f'phim_ban_do/{MA}_timeline.json'))
tong=T['tong'];ke={d['n']:d for d in T['doan'] if d['tu']=='ke'}
tm=lambda k:(ke[C['ke_id']+k]['bat_dau'] if C['ke_id']+k in ke else None)
m=sfx.Mix(tong+2,seed=29)
for a,b,mo in C['nhac']:
    t0=tm(a);nb=tm(b+1);t1=nb if nb is not None else tong
    sfx.music(m,max(0,t0-.5),min(tong,t1+.5),mo,1.0)
w=f'/tmp/nhac_{MA}.wav';sfx.write(m,w,tong+2)
subprocess.run(['ffmpeg','-v','error','-y','-i',w,'-c:a','aac','-b:a','128k',f'/tmp/nhac_{MA}.m4a'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[1],'-i',f'/tmp/nhac_{MA}.m4a','-filter_complex',
 "[1:a]aformat=sample_rates=24000:channel_layouts=mono,volume=0.6[m];[0:a]asplit[v1][v2];[m][v2]sidechaincompress=threshold=0.02:ratio=5:attack=40:release=700[md];[v1][md]amix=inputs=2:duration=first:normalize=0[a]",
 '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','160k',sys.argv[2]],check=True);print('xong',sys.argv[2])
