#!/bin/bash
cd /home/claude/ink
F=${1:-scenes_cn19.js}
for s in $(python3 - $F <<'PY'
import re,sys
s=open(sys.argv[1]).read()
n=re.findall(r"D19\('(\w+)'",s)
for e in re.findall(r"STD19\((\d+)",s): n+=[f'cnAsk{e}',f'cnBook{e}',f'cnVerdict{e}',f'cnAsk{e}b']
print(' '.join(n))
PY
); do
python3 - "$s" <<'PY'
import json,sys
json.dump({'scenes':[{'a':0,'b':10,'scene':sys.argv[1],'p':{},'label':'','dark':0}],'sent':[[50,51,'x']],'total':10,'paras':[{'s':50,'e':51}]},open('tl13.json','w'))
PY
ENDT=x python3 assemble13.py >/dev/null
rm -rf fr13; python3 render13.py 8171 prev 3 > t.log 2>&1
if [ -f fr13/p0000.jpg ]; then cp fr13/p0000.jpg /tmp/sc/$s.jpg; echo OK $s; else echo FAIL $s $(grep -o "TypeError.*\|ReferenceError.*" t.log | head -n 1 | cut -c1-200); fi
done
echo TESTDONE
