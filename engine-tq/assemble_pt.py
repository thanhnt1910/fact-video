import subprocess,os
subprocess.run(['python3','assemble_hs.py'],check=True,capture_output=True)
h=open('index13.html').read()
add='<script>'+open('costume_vn.js').read()+'\n'+open('costume_nx.js').read()+'\n'+open('scenes_pt.js').read()+'\n'+open('pt_frame.js').read()+'</script>\n'
i=h.rindex('</body>');h=h[:i]+add+h[i:]
open('index13.html','w').write(h)
