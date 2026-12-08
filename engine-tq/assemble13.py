exec(open('assemble.py').read().split("r=lambda f")[0])
r=lambda f:open(f).read()
W10="Object.assign(WHO,{keeper:{cos:'ru_keeper',talk:1},trav:{cos:'ru_trav',talk:1},stol:{cos:'mod_woman',talk:1},bel:{cos:'mod_doc',talk:1},kry:{cos:'mod_ru',talk:1},hist:{cos:'mod_sci',talk:1},tre:{cos:'ru_kid'}});\n"
cam=r('scenes_cam.js')+'\n'+r('scenes_cam2.js')+'\n'+r('scenes_cam3.js')+'\n'
b=rep(b,'{CARD}','Tập 10 · Hoàng tử Dmitry chết ở Uglich')if '{CARD}' in b else b.replace('Tập 7 · Kiến Văn đế đã đi đâu sau năm 1402?','Tập 10 · Hoàng tử Dmitry chết ở Uglich')
i12=rep(b,mark,r('costume.js')+'\n'+r('costume_ru.js')+'\nEPC=EPC10;\n'+cam+r('scenes_mong.js')+'\n'+r('scenes_rus.js')+'\n'+r('scenes_rus2.js')+'\n'+r('costume_cn.js')+'\n'+r('scenes_cn.js')+'\n'+r('scenes_cn2.js')+'\n'+r('scenes_cn3.js')+'\n'+r('scenes_cn4.js')+'\n'+r('scenes_cn5.js')+'\n'+r('scenes_cn6.js')+'\n'+r('scenes_cn7.js')+'\n'+r('scenes_cn8.js')+'\n'+r('scenes_cn9.js')+'\n'+r('scenes_cn10.js')+'\n'+r('scenes_cn11.js')+'\n'+r('scenes_cn12.js')+'\n'+r('scenes_cn13.js')+'\n'+r('scenes_cn14.js')+'\n'+r('scenes_cn15.js')+'\n'+r('scenes_cn16.js')+'\n'+r('scenes_cn17.js')+'\n'+r('scenes_cn18.js')+'\n'+r('scenes_cn19.js')+'\n'+r('scenes_cn20.js')+'\n'+r('scenes_cn21.js')+'\n'+r('scenes_cn22.js')+'\n'+r('scenes_cn23.js')+'\n'+r('cam_wrap.js')+'\n'+r('faceRig.js')+'\n'+r('scenes_tq.js')+'\n'+W10+mark)
i12=rep(i12,"g.fillRect(110,590+i*34,cl(0,.2+i*.1,u)*120,6)}palm(70,1040,1.3,t);","g.fillRect(110,590+i*34,cl(0,.2+i*.1,u)*120,6)}")
i12=i12.replace('SCENES[sc.scene](u,tm,sc.p||{})','(window.TM=tm,window.EMO=(sc.p||{}).emo,window.CAMW(sc,u,(uu)=>SCENES[sc.scene](uu,tm,sc.p||{})))').replace('SCENES[sc.scene](u,t,sc.p||{})','(window.TM=t,window.EMO=(sc.p||{}).emo,window.CAMW(sc,u,(uu)=>SCENES[sc.scene](uu,t,sc.p||{})))')
i12=i12.replace('Tập 10 · Hoàng tử Dmitry chết ở Uglich',__import__('os').environ.get('ENDT','TAM QUỐC')).replace('HỒ SƠ BÍ ẨN THẾ GIỚI','TAM QUỐC')
open('index13.html','w').write(i12);print(len(i12))
