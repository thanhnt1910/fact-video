"""Chạy: python xom_no_code/test_binh_luan_fb.py. Không gọi Facebook thật."""
import sys, tempfile, unittest
from datetime import datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import binh_luan_fb as b
import dang_fb as d

THAT = d.TAP
GIO = datetime(2026, 12, 25, 18, 0, tzinfo=d.VN)
BL = b.gio_binh_luan('s1t3', {'gio': GIO.isoformat()})   # giờ bình luận của tập trong bài kiểm


class Thu(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); g = Path(self.t.name)
        self.goc = (d.TAP, d.THU_MUC, d.goi)
        d.TAP, d.THU_MUC, d.goi = g / 'tap', g / 'kh', self.goi
        d.THU_MUC.mkdir()
        self.len_song, self.binh_luan, self.loi, self.gui = True, [], None, 0
        for t in ('s1t1', 's1t3'):
            p = d.TAP / t / 'dang'; p.mkdir(parents=True)
            (p / 'bai-dang.md').write_text('## Bài đăng\nHỏi đầu?\nKể.\n\nHỏi cuối?\n\n#Tag\n\n## Bình luận ghim\nGhim?\n', 'utf-8')
        d.ghi_json(d.THU_MUC / 'da-hen.json', {'s1t1': {'gio': '2026-12-25T12:00:00+07:00', 'tinh_trang': 'da-dang-tay'},
                                               's1t3': {'gio': GIO.isoformat(), 'tinh_trang': 'da-hen', 'video_id': 'V3'}})

    def tearDown(self): d.TAP, d.THU_MUC, d.goi = self.goc; self.t.cleanup()

    def goi(self, url, tok, data=None, tep=None):
        if data is not None:
            self.gui += 1
            if self.loi == 'mat-tra-loi': self.binh_luan.append({'id': 'C1', 'message': data['message'], 'from': {'id': '111'}})
            if self.loi: raise (d.TuChoi if self.loi == 'tu-choi' else d.KhongRo)('x')
            self.binh_luan.append({'id': 'C1', 'message': data['message'], 'from': {'id': '111'}})
            return {'id': 'C1'}
        return {'data': self.binh_luan} if '/comments' in url else {'published': self.len_song}

    def chay(self, phut=5): return b.chay(BL + timedelta(minutes=phut), '111', 'T')
    def so(self): return d.doc_json(d.THU_MUC / 'da-binh-luan.json', {})

    def test_mot_lan(self):
        self.assertEqual(self.chay(), (False, [])); self.chay()
        self.assertEqual([c['message'] for c in self.binh_luan], ['Hỏi cuối?'])
        self.assertEqual(self.so()['s1t3']['tinh_trang'], 'da-binh-luan'); self.assertNotIn('s1t1', self.so())

    def test_chua_den_gio_qua_han_chua_len(self):
        self.chay(-1); self.chay(49 * 60); self.len_song = False
        self.assertEqual(self.chay(), (False, ['s1t3'])); self.assertEqual(self.gui, 0)

    def test_mat_mang_khong_trung(self):
        self.loi = 'mat-tra-loi'; self.assertTrue(self.chay()[0]); self.loi = None
        self.assertFalse(self.chay()[0]); self.assertEqual((self.gui, len(self.binh_luan)), (1, 1))

    def test_nguoi_khac_viet_cung_cau(self):
        self.binh_luan.append({'id': 'X', 'message': 'Hỏi cuối?', 'from': {'id': '5'}}); self.chay(); self.assertEqual(self.gui, 1)

    def test_tu_choi_ba_lan_thi_thoi(self):
        self.loi = 'tu-choi'
        for _ in range(5): self.chay()
        self.assertEqual(self.gui, 3)

    def test_cho_den_gio(self):
        gio, ngu = [GIO - timedelta(hours=4)], []
        def ngu_(s): ngu.append(s); gio[0] += timedelta(seconds=s); self.len_song = len(ngu) > 1
        self.assertEqual(b.chinh('111', 'T', timedelta(hours=5), lambda: gio[0], ngu_, lambda: None), 0)
        self.assertEqual((ngu, self.gui), ([(BL - GIO).total_seconds() + 4 * 3600 + 1, 120], 1))
        gio[0] = GIO - timedelta(hours=6); ngu.clear(); d.ghi_json(d.THU_MUC / 'da-binh-luan.json', {})
        b.chinh('111', 'T', timedelta(hours=5), lambda: gio[0], ngu_, lambda: None); self.assertEqual(ngu, [])

    def test_ngau_nhien_30_den_60_phut(self):
        phut = []
        for s in range(1, 9):
            for t in range(1, 26):
                h = {'gio': (GIO + timedelta(days=t)).isoformat()}
                g = b.gio_binh_luan('s%dt%d' % (s, t), h)
                self.assertEqual(g, b.gio_binh_luan('s%dt%d' % (s, t), h))
                phut.append((g - datetime.fromisoformat(h['gio'])).total_seconds() / 60)
        self.assertTrue(30 < min(phut) < 34 and 54 < max(phut) < 58, (min(phut), max(phut)))
        self.assertGreater(len(set(phut)), 150)

    def test_con_viec(self):
        self.assertTrue(b.con_viec(GIO - timedelta(days=3))); self.assertFalse(b.con_viec(GIO + timedelta(hours=49)))
        self.chay(); self.assertFalse(b.con_viec(GIO + timedelta(hours=1)))

    def test_bai_that(self):
        d.TAP = THAT
        for p in THAT.glob('*/dang/bai-dang.md'):
            cau = b.cau_hoi(p.parent.parent.name)
            self.assertTrue(cau.endswith('?') and 10 < len(cau) < 200, (p, cau))


if __name__ == '__main__':
    unittest.main()
