import sys,base64,threading,http.server,socketserver,os
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/ink')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
socketserver.TCPServer.allow_reuse_address=True
srv=socketserver.TCPServer(('127.0.0.1',8480),Q);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=br.new_page(viewport={'width':720,'height':1280});pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('http://127.0.0.1:8480/index13.html');pg.wait_for_function('window.ready===true',timeout=60000)
    pg.evaluate('window.setTL('+open('tl13.json').read()+')')
    d=pg.evaluate('''()=>{const rows=[["vn_mom","shout"],["vn_kid","fear"],["vn_grandpa","think"],["vn_grandma","smile"],["vn_dad","doubt"],["vn_girl","sad"],["vn_farmer","shock"],["vn_dadAo","anger"]];
     g.save();g.setTransform(1,0,0,1,0,0);g.fillStyle='#fff';g.fillRect(0,0,720,1280);g.restore();
     for(let r=0;r<2;r++){g.save();g.translate(0,r*405);g.beginPath();g.rect(0,0,720,405);g.clip();
       PBG.nhaviet(0,null);
       for(let i=0;i<4;i++){const [cs,em]=rows[r*4+i];cfig(90+i*180,380,1.9,{cos:cs,emo:em,tt:1.0+i*.3,talk:em==='shout'});}
       g.restore()}
     return g.canvas.toDataURL('image/png')}''')
    open('/tmp/nx_test.png','wb').write(base64.b64decode(d.split(',')[1]))
