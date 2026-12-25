"""Chạy: python xom_no_code/test_dang_fb.py. Dùng Facebook giả trên máy, không gọi Facebook thật."""
import json, re, sys, tempfile, threading, unittest, urllib.parse
from datetime import datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dang_fb as d

THAT = d.TAP
NOW = datetime(2026, 12, 25, 8, 0, tzinfo=d.VN)
VIDEO = bytes(range(256)) * 10   # 2560 byte, máy chủ giả chia đoạn 1000 byte
MT = {'FB_PAGE_ID_XOM_NO': '111', 'FB_PAGE_TOKEN_XOM_NO': 'TOKENBIMAT', 'FB_PAGE_ID_NEP_XUA': '999'}


class Gia(BaseHTTPRequestHandler):
    def log_message(self, *a): pass

    def tra(self, o, ma=200):
        b = json.dumps(o).encode()
        self.send_response(ma); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        s, p = self.server, urllib.parse.urlparse(self.path).path
        s.nhat_ky.append(('GET', self.path))
        if p.endswith('/me'): self.tra({'id': s.me, 'name': 'Page Thu'})
        elif p.endswith('/debug_token'):
            self.tra({'data': {'is_valid': True, 'type': 'PAGE', 'expires_at': 0, 'scopes': s.quyen}})
        elif p.endswith('/scheduled_posts'): self.tra({'data': s.da_co})
        elif p.strip('/') in s.video: self.tra(s.video[p.strip('/')])
        else: self.tra({'data': []})

    def do_DELETE(self):
        s, v = self.server, urllib.parse.urlparse(self.path).path.strip('/')
        s.nhat_ky.append(('XOA', v))
        if s.hong == 'xoa': return self.tra({'error': {'message': 'khong cho xoa'}}, 400)
        del s.video[v]; self.tra({'success': True})

    def do_POST(self):
        s, than = self.server, self.rfile.read(int(self.headers['Content-Length']))
        loai = self.headers['Content-Type']
        if 'multipart' in loai:
            q, b = {}, loai.split('boundary=')[1].encode()
            for phan in than.split(b'--' + b)[1:-1]:
                dau, nd = phan[2:-2].split(b'\r\n\r\n', 1)
                q[re.search(rb'name="(\w+)"', dau)[1].decode()] = nd
        else: q = dict(urllib.parse.parse_qsl(than.decode()))
        if self.path.endswith('/thumbnails'):
            s.nhat_ky.append(('BIA', q['source']))
            return self.tra({'error': {'message': 'bia hong'}}, 400) if s.hong == 'bia' else self.tra({'success': True})
        pha = q['upload_phase'] if isinstance(q['upload_phase'], str) else q['upload_phase'].decode()
        s.nhat_ky.append((pha, q))
        moc = lambda x: {'start_offset': str(x), 'end_offset': str(min(x + 1000, len(VIDEO)))}
        if pha == 'start': s.nhan = b''; return self.tra({'upload_session_id': 'P1', 'video_id': 'V1', **moc(0)})
        if pha == 'transfer':
            if s.hong == 'rot-mot-lan' and not s.da_rot: s.da_rot = True; return self.tra({}, 503)
            assert int(q['start_offset']) == len(s.nhan)
            s.nhan += q['video_file_chunk']; return self.tra(moc(len(s.nhan)))
        if s.hong == 'finish-400': return self.tra({'error': {'message': 'sai TOKENBIMAT'}}, 400)
        if s.hong == 'finish-500': return self.tra({}, 500)
        self.tra({'success': True})


class Thu(unittest.TestCase):
    def setUp(self):
        self.s = s = ThreadingHTTPServer(('127.0.0.1', 0), Gia)
        s.nhat_ky, s.da_co, s.hong, s.da_rot, s.me, s.nhan, s.quyen = [], [], None, False, '111', b'', sorted(d.QUYEN)
        s.video = {}
        threading.Thread(target=s.serve_forever, kwargs={'poll_interval': 0.02}, daemon=True).start()
        self.t = tempfile.TemporaryDirectory(); g = Path(self.t.name)
        d.API = d.API_VIDEO = 'http://127.0.0.1:%d/' % s.server_port
        d.TAP, d.THU_MUC, d.NGHI = g / 'tap', g / 'kh', 0
        d.THU_MUC.mkdir()
        for t in ('s1t1', 's1t2', 's1t3'):
            p = d.TAP / t / 'dang'; p.mkdir(parents=True)
            (p / 'x.mp4').write_bytes(VIDEO); (p / 'bia-x.jpg').write_bytes(b'JPG')
            (p / 'bai-dang.md').write_text(f'# A\n\n## Tiêu đề\nTên {t}\n\nDự phòng:\n- B\n\n## Bài đăng\nNội dung {t}\n\n#Tag\n\n## Bình luận ghim\nKhông lấy\n', 'utf-8')

    def tearDown(self): self.s.shutdown(); self.s.server_close(); self.t.cleanup()

    def hen(self, *ds, xem_truoc=False, **mt):
        cfg = {'xem_truoc': xem_truoc, 'hen': [{'tap': t, 'gio': g, 'duyet': True} for t, g in ds]}
        return d.chay(cfg, {**MT, **mt}, NOW)

    def so(self): return d.doc_json(d.THU_MUC / 'da-hen.json', {})
    def pha(self, ten): return [q for p, q in self.s.nhat_ky if p == ten]

    def test_hen_dung(self):
        kq, ok = self.hen(('s1t1', '2026-12-25T19:00:00+07:00'))
        self.assertTrue(ok, kq); f = self.pha('finish')[0]
        self.assertEqual(self.s.nhan, VIDEO)
        self.assertEqual((f['title'], f['description']), ('Tên s1t1', 'Tên s1t1\n#XomNo #FM93MHz'))
        self.assertEqual((f['published'], f['unpublished_content_type']), ('false', 'SCHEDULED'))
        self.assertEqual(int(f['scheduled_publish_time']), int(datetime(2026, 12, 25, 12, tzinfo=d.timezone.utc).timestamp()))
        self.assertEqual(self.pha('BIA'), [b'JPG']); self.assertEqual(self.so()['s1t1']['tinh_trang'], 'da-hen')
        self.assertFalse(self.hen(('s1t1', '2026-12-26T19:00:00+07:00'))[1]); self.assertEqual(len(self.pha('finish')), 1)

    def test_xem_truoc_khong_goi_facebook(self):
        kq, ok = self.hen(('s1t1', '2026-12-25T19:00:00+07:00'), xem_truoc=True, FB_PAGE_TOKEN_XOM_NO='')
        self.assertTrue(ok, kq); self.assertEqual(self.s.nhat_ky, [])
        d.chay({'hen': [{'tap': 's1t1', 'gio': '2026-12-25T19:00:00+07:00', 'duyet': True}]}, MT, NOW)   # quên ghi xem_truoc
        self.assertEqual(self.s.nhat_ky, [])

    def test_khong_nham_page(self):
        g = ('s1t1', '2026-12-25T19:00:00+07:00')
        self.assertFalse(self.hen(g, FB_PAGE_ID_XOM_NO='999')[1]); self.assertEqual(self.s.nhat_ky, [])
        self.s.me = '222'; self.assertFalse(self.hen(g)[1]); self.assertEqual(self.pha('start'), [])

    def test_mot_loi_thi_khong_gui_tap_nao(self):
        ok_, gio = ('s1t1', '2026-12-25T19:00:00+07:00'), '2026-12-26T%02d:00:00+07:00'
        for xau in [('s1t2', '2026-12-25T21:00:00+07:00'), ('s1t2', '2026-12-25T08:10:00+07:00'), ('s1t2', '2027-02-25T08:10:00+07:00'),
                    ('s1t2', '2026-12-26T19:00:00'), ('s9t9', gio % 19), ('../x', gio % 19)]:
            self.assertFalse(self.hen(ok_, xau)[1], xau)
        self.assertFalse(self.hen(('s1t1', gio % 8), ('s1t2', gio % 13), ('s1t3', gio % 19))[1])
        self.assertFalse(d.chay({'xem_truoc': False, 'hen': [{'tap': 's1t1', 'gio': gio % 19}]}, MT, NOW)[1])
        self.assertEqual(self.pha('start'), [])

    def test_noi_dung_da_co(self):
        self.s.da_co = [{'id': '1', 'message': 'Tên s1t1 #XomNo #FM93MHz'}]
        kq, ok = self.hen(('s1t1', '2026-12-25T19:00:00+07:00'))
        self.assertTrue(ok); self.assertIn('bo_qua', kq['hen'][0]); self.assertEqual(self.pha('start'), [])

    def test_loi_giua_chung(self):
        hai = [('s1t1', '2026-12-25T12:00:00+07:00'), ('s1t2', '2026-12-25T19:00:00+07:00')]
        self.s.hong = 'finish-400'; kq, ok = self.hen(*hai)
        self.assertFalse(ok); self.assertEqual(self.so(), {}); self.assertNotIn('TOKENBIMAT', json.dumps(kq))
        self.assertEqual(len(self.pha('start')), 1)
        self.s.hong = 'finish-500'; self.assertFalse(self.hen(*hai)[1])
        self.assertEqual({k: v['tinh_trang'] for k, v in self.so().items()}, {'s1t1': 'khong-ro'})
        n = len(self.pha('finish')); self.assertFalse(self.hen(*hai)[1]); self.assertEqual(len(self.pha('finish')), n)

    def test_rot_mang_va_bia_hong(self):
        self.s.hong = 'rot-mot-lan'; self.assertTrue(self.hen(('s1t1', '2026-12-25T12:00:00+07:00'))[1])
        self.assertEqual(self.s.nhan, VIDEO)
        self.s.hong = 'bia'; kq, ok = self.hen(('s1t2', '2026-12-25T19:00:00+07:00'))
        self.assertTrue(ok); self.assertIn('LỖI', kq['hen'][0]['bia'])

    def thay(self, xem_truoc=False, duyet=True, now=NOW, tap='s1t1'):
        return d.chay({'xem_truoc': xem_truoc, 'thay': [{'tap': tap, 'duyet': duyet}]}, MT, now)

    def dang_hen(self, **o):
        gio = '2026-12-25T18:00:00+07:00'
        d.ghi_json(d.THU_MUC / 'da-hen.json', {'s1t1': {'gio': gio, 'tinh_trang': 'da-hen', 'video_id': 'V0'}})
        self.s.video = {'V0': {'id': 'V0', 'published': False, 'scheduled_publish_time': '2026-12-25T11:00:00+0000',
                               'description': 'Tên s1t1\n#XomNo #FM93MHz', **o}}
        return gio

    def test_thay_dung(self):
        gio = self.dang_hen()
        self.assertTrue(self.thay(xem_truoc=True)[1]); self.assertEqual(self.pha('start') + self.pha('XOA'), [])
        kq, ok = self.thay(); self.assertTrue(ok, kq)
        thu_tu = [p for p, _ in self.s.nhat_ky if p in ('transfer', 'XOA', 'finish')]
        self.assertEqual(thu_tu, ['transfer'] * 3 + ['XOA', 'finish'])   # gửi xong mới xoá, xoá xong mới tạo
        self.assertEqual(self.pha('XOA'), ['V0']); self.assertEqual(self.s.nhan, VIDEO)
        self.assertEqual(int(self.pha('finish')[0]['scheduled_publish_time']), int(datetime.fromisoformat(gio).timestamp()))
        self.assertEqual(self.so()['s1t1'], {'gio': gio, 'tinh_trang': 'da-hen', 'video_id': 'V1'})

    def test_thay_bi_chan(self):
        for o in [{'published': True}, {'scheduled_publish_time': '2026-12-25T12:00:00+0000'}, {'scheduled_publish_time': None}, {'description': 'khác'}]:
            self.dang_hen(**o); self.assertFalse(self.thay()[1], o)
        self.dang_hen(); self.assertFalse(self.thay(duyet=False)[1]); self.assertFalse(self.thay(tap='s1t2')[1])
        self.assertFalse(self.thay(now=datetime(2026, 12, 25, 17, 45, tzinfo=d.VN))[1])
        self.assertEqual(self.pha('start') + self.pha('XOA'), [])

    def test_thay_xoa_hong_thi_giu_bai_cu(self):
        self.dang_hen(); truoc = self.so(); self.s.hong = 'xoa'
        kq, ok = self.thay(); self.assertFalse(ok); self.assertIn('loi', kq)
        self.assertEqual(self.pha('finish'), []); self.assertEqual(self.so(), truoc)

    def test_gui_lai_bia(self):
        self.dang_hen(); lenh = {'bia': [{'tap': 's1t1'}]}
        self.assertEqual(d.chay(lenh, MT, NOW), ({'bia': {'s1t1': 'đã nhận'}}, True)); self.assertEqual(self.pha('BIA'), [b'JPG'])
        self.s.hong = 'bia'; self.assertFalse(d.chay(lenh, MT, NOW)[1])
        self.assertEqual(self.pha('start') + self.pha('XOA'), [])

    def test_kiem_token(self):
        self.assertTrue(d.chay({'kiem_token': True}, MT, NOW)[1])
        self.s.quyen = ['pages_show_list']; kq, ok = d.chay({'kiem_token': True}, MT, NOW)
        self.assertFalse(ok); self.assertIn('pages_manage_posts', kq['thieu_quyen'])
        self.assertFalse(d.chay({'kiem_token': True}, {}, NOW)[1])
        self.assertNotIn('Authorization', str(self.s.nhat_ky))

    def test_bai_that(self):
        d.TAP = THAT; tap = sorted(p.parent.parent.name for p in THAT.glob('*/dang/bai-dang.md'))
        self.assertTrue(tap)
        for t in tap:
            td, nd = d.doc_bai(t)
            self.assertIn('Tập', td); self.assertEqual(nd, td + '\n#XomNo #FM93MHz')
            self.assertNotIn('Dự phòng', td); self.assertNotIn('**', td)

    def test_thieu_tieu_de(self):
        f = d.TAP / 's1t1' / 'dang' / 'bai-dang.md'
        f.write_text('# A\n\n## Tiêu đề\n\n## Bài đăng\nNội dung\n', 'utf-8')
        kq, ok = self.hen(('s1t1', '2026-12-25T19:00:00+07:00'))
        self.assertFalse(ok); self.assertEqual(kq['hen'][0]['loi'], ['thiếu tiêu đề']); self.assertEqual(self.s.nhat_ky[1:], [])


if __name__ == '__main__':
    unittest.main()
