import json
S=[
"Ngồi rung đùi, ông bà bảo là rung hết lộc ra khỏi nhà.",
"Bữa cơm tối, chú ngồi vắt chân, đùi cứ rung bần bật.",
"Ông đặt đũa xuống, khẽ lắc đầu.",
"Bé tròn mắt hỏi, sao rung đùi lại mất lộc hả ông?",
"Ông bảo, người xưa tin, lộc vào nhà cần chỗ ngồi yên, chân cứ rung thì lộc cũng rung rơi mất.",
"Có người còn bảo, ai hay rung đùi thì khó giữ của.",
"Nên ông bà dặn con cháu từ nhỏ, ngồi cho yên, đừng rung đùi.",
"Bé nhìn chú, bắt chước rung thử, rồi hỏi, vậy con rung thì sao hả ông?",
"Ông cười, con rung nữa là cái ghế rung theo, nước canh cũng sánh ra bát đấy.",
"Rồi ông dịu giọng, ngoài chuyện lộc, còn một lẽ rất đời thường.",
"Người ngồi rung đùi, nhìn vào thấy lơ đễnh, thiếu nghiêm túc, như chẳng yên tâm điều gì.",
"Người ngồi đối diện cũng khó chịu, bàn ghế rung theo, câu chuyện cũng đứt quãng.",
"Khi bàn chuyện làm ăn, vay mượn, ngồi bồn chồn như thế khó khiến người ta tin.",
"Chuyện làm ăn mà thiếu người tin, thì tiền bạc cũng khó vào nhà.",
"Hóa ra, rung đùi rơi lộc, là vì rung mất cả sự tin cậy.",
"Chân hay rung là lúc lòng chưa yên.",
"Nên người xưa dặn ngồi cho yên, cũng là dặn giữ cho lòng yên.",
"Chú nghe xong, đặt chân xuống, ngồi thẳng lưng, cười gượng.",
"Bé cũng ngồi ngay ngắn, hai chân đặt sát đất, tay cầm đũa.",
"Ông gật đầu, gắp cho bé miếng thịt, bảo, ngồi yên mới ăn ngon.",
"Cả nhà cười vui, bữa cơm lại ấm, tiếng đũa chạm bát nghe thật yên.",
"Lời dặn ấy vừa là niềm tin giữ lộc, vừa là cách dạy con giữ dáng ngồi và giữ chữ tín.",
"Nhà bạn, ông bà có dặn không được rung đùi không?",
"Bình luận cho mình biết.",
]
json.dump(S,open('/tmp/hf/loi23.json','w'),ensure_ascii=False)
G=[(0,3),(3,7),(7,11),(11,15),(15,18),(18,21),(21,22),(22,24)]
T=['nx_vui_hook','nx_vui','nx_vui','nx_vui','nx_vui_wry','nx_vui','nx_vui','nx_vui_ask']
out=[]
for i,(a,b) in enumerate(G):
    t=' '.join(S[a:b])
    out.append({"n":2594001+i,"chuong":110,"nhip":"story","tone":T[i],"text":t,"tts":t,"hien":t,"doan":"NGỒI RUNG ĐÙI"})
json.dump(out,open('ke-hoach/thu-giong-hai/nx23_full.json','w'),ensure_ascii=False,indent=1)
