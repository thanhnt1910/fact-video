import sys,base64,threading,http.server,socketserver,os,time
from playwright.sync_api import sync_playwright
port=int(sys.argv[1]); mode=sys.argv[2]; fps=24
os.chdir('/home/claude/ink')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.TCPServer(('127.0.0.1',port),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
if mode=='prev': idx=[(f'p{i:04d}',float(x)) for i,x in enumerate(sys.argv[3].split(','))]
else:
    a,b=int(sys.argv[3]),int(sys.argv[4]); idx=[(f'f{i:04d}',i/fps) for i in range(a,b)]
os.makedirs('fr13',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=br.new_page(viewport={'width':720,'height':1280});pg.on('pageerror',lambda e:print('ERR',e))
    pg.on('console',lambda m:print('JS',m.text) if m.type=='error' else None)
    pg.goto(f'http://127.0.0.1:{port}/index13.html');pg.wait_for_function('window.ready===true',timeout=60000);pg.evaluate('window.setTL('+open('/home/claude/ink/tl13.json').read()+')')
    t0=time.time()
    for n,t in idx:
        d=pg.evaluate(f'window.frame({t})')
        open(f'fr13/{n}.jpg','wb').write(base64.b64decode(d.split(',')[1]))
    print('done',len(idx),round(time.time()-t0,1))
