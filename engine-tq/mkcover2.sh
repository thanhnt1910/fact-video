#!/bin/bash
# usage: mkcover2.sh <scene> <t> <l1> <l2> <out.jpg>
cd /home/claude/ink
python3 - "$1" <<'PY'
import json,sys
json.dump({'scenes':[{'a':0,'b':10,'scene':sys.argv[1],'p':{},'label':'','dark':0}],'sent':[[50,51,'x']],'total':10,'paras':[{'s':50,'e':51}]},open('tl13.json','w'))
PY
ENDT=x python3 assemble13.py >/dev/null
rm -rf fr13; python3 render13.py 8171 prev $2 2>&1 | grep -v 404 | tail -1
sed -e "s#dd.rectangle((0,1330,1080,1920),fill=(0,0,0,235))#dd.rectangle((0,1720,1080,1920),fill=(0,0,0,190))#" mkcover.py > mkcover_c.py
python3 - "$3" "$4" "$5" <<'PY'
import sys,subprocess
s=open('/home/claude/ink/mkcover_c.py').read()
s=s.replace("subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',ss,'-i',vid,'-frames:v','1','/tmp/c.jpg'],check=True)","import shutil;shutil.copy('/home/claude/ink/fr13/p0000.jpg','/tmp/c.jpg')")
s=s.replace("vid,ss,l1,l2,out=sys.argv[1:6]","l1,l2,out=sys.argv[1:4]")
exec(compile(s,'c','exec'))
PY
