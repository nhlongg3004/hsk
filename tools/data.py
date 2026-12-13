import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HW = os.environ.get('HANZI_WRITER_DATA', os.path.join(ROOT, 'node_modules', 'hanzi-writer-data'))

# Vocabulary of Giáo trình New HSK 1, lessons 1–3 (from the textbook's 生词 boxes).
# Fields: l lesson, h hanzi, p pinyin, t word class, m meaning, hv Hán-Việt, r radicals, pn proper noun
V = [
 # Bài 1
 (1,'你好','nǐ hǎo','','xin chào, chào bạn','Nhĩ hảo','亻 Nhân đứng; 女 Nữ',0),
 (1,'大家','dàjiā','đt.','mọi người','Đại gia','大 Đại; 宀 Miên',0),
 (1,'好','hǎo','tt.','tốt, khỏe','Hảo','女 Nữ',0),
 (1,'学生','xuéshēng','dt.','học sinh, sinh viên','Học sinh','子 Tử; 生 Sinh',0),
 (1,'们','men','htố.','dùng sau đại từ nhân xưng hoặc danh từ để chỉ số nhiều','Môn','亻 Nhân đứng',0),
 (1,'老师','lǎoshī','dt.','thầy giáo, cô giáo, giáo viên','Lão sư','老 Lão; 巾 Cân',0),
 (1,'您','nín','đt.','ngài, ông, bà… (ngôi thứ hai, trang trọng)','Nâm','心 Tâm',0),
 (1,'你们','nǐmen','đt.','các bạn, các anh, các chị… (ngôi thứ hai số nhiều)','Nhĩ môn','亻 Nhân đứng',0),
 (1,'谢谢','xièxie','đgt.','cảm ơn','Tạ tạ','讠 Ngôn',0),
 (1,'不客气','bú kèqi','','đừng khách sáo, không có gì','Bất khách khí','一 Nhất; 宀 Miên; 气 Khí',0),
 (1,'同学','tóngxué','dt.','bạn học','Đồng học','冂 Quynh; 子 Tử',0),
 (1,'再见','zàijiàn','đgt.','tạm biệt','Tái kiến','冂 Quynh; 见 Kiến',0),
 (1,'王老师','Wáng lǎoshī','','cô Vương','Vương lão sư','王 Vương',1),
 # Bài 2
 (2,'请问','qǐngwèn','đgt.','xin hỏi','Thỉnh vấn','讠 Ngôn; 门 Môn',0),
 (2,'你','nǐ','đt.','bạn, anh, chị, em… (ngôi thứ hai số ít)','Nhĩ','亻 Nhân đứng',0),
 (2,'叫','jiào','đgt.','gọi là, tên là','Khiếu','口 Khẩu',0),
 (2,'什么','shénme','đt.','gì, cái gì','Thập ma','亻 Nhân đứng; 丿 Phiệt',0),
 (2,'名字','míngzi','dt.','tên','Danh tự','口 Khẩu; 子 Tử',0),
 (2,'我','wǒ','đt.','tôi, mình… (ngôi thứ nhất số ít)','Ngã','戈 Qua',0),
 (2,'不','bù','phó.','không','Bất','一 Nhất',0),
 (2,'是','shì','đgt.','là','Thị','日 Nhật',0),
 (2,'对不起','duìbuqǐ','đgt.','xin lỗi','Đối bất khởi','又 Hựu; 一 Nhất; 走 Tẩu',0),
 (2,'没关系','méi guānxi','','không sao, không có gì','Một quan hệ','氵 Thủy; 丷 Bát; 糸 Mịch',0),
 (2,'没事','méishì','đgt.','không sao, không có gì','Một sự','氵 Thủy; 亅 Quyết',0),
 (2,'很','hěn','phó.','rất','Ngận','彳 Xích',0),
 (2,'高兴','gāoxìng','tt.','vui, vui vẻ','Cao hứng','高 Cao; 八 Bát',0),
 (2,'认识','rènshi','đgt.','quen, làm quen','Nhận thức','讠 Ngôn',0),
 (2,'也','yě','phó.','cũng','Dã','乙 Ất',0),
 (2,'陈天中','Chén Tiānzhōng','','Trần Thiên Trung (tên người)','Trần Thiên Trung','阝 Phụ; 大 Đại; 丨 Cổn',1),
 (2,'白家月','Bái Jiāyuè','','Bạch Gia Nguyệt (tên người)','Bạch Gia Nguyệt','白 Bạch; 宀 Miên; 月 Nguyệt',1),
 (2,'安妮','Ānnī','','Annie (tên người)','An Ni','宀 Miên; 女 Nữ',1),
 (2,'李文','Lǐ Wén','','Lý Văn (tên người)','Lý Văn','木 Mộc; 文 Văn',1),
 # Bài 3
 (3,'人','rén','dt.','người','Nhân','人 Nhân',0),
 (3,'的','de','trợ.','của (dùng sau định ngữ)','Đích','白 Bạch',0),
 (3,'这','zhè','đt.','này, đây','Giá','辶 Sước',0),
 (3,'谁','shéi / shuí','đt.','ai','Thùy','讠 Ngôn',0),
 (3,'女朋友','nǚpéngyou','dt.','bạn gái, người yêu','Nữ bằng hữu','女 Nữ; 月 Nguyệt; 又 Hựu',0),
 (3,'哪','nǎ','đt.','nào','Na','口 Khẩu',0),
 (3,'国','guó','dt.','quốc gia, đất nước','Quốc','囗 Vi',0),
 (3,'她','tā','đt.','cô ấy, chị ấy, bạn ấy…','Tha','女 Nữ',0),
 (3,'喂','wèi','ct.','a lô','Uy','口 Khẩu',0),
 (3,'姐姐','jiějie','dt.','chị gái','Tỷ tỷ','女 Nữ',0),
 (3,'工作','gōngzuò','dt.','công việc','Công tác','工 Công; 亻 Nhân đứng',0),
 (3,'还','hái','phó.','vẫn','Hoàn','辶 Sước',0),
 (3,'忙','máng','tt.','bận, bận rộn','Mang','忄 Tâm đứng',0),
 (3,'吗','ma','trợ.','… phải không? (cuối câu để hỏi)','Ma','口 Khẩu',0),
 (3,'对','duì','tt.','đúng','Đối','又 Hựu',0),
 (3,'太','tài','phó.','quá, lắm','Thái','大 Đại',0),
 (3,'我们','wǒmen','đt.','chúng tôi, chúng ta (ngôi thứ nhất số nhiều)','Ngã môn','戈 Qua; 亻 Nhân đứng',0),
 (3,'想','xiǎng','đgt.','nhớ','Tưởng','心 Tâm',0),
 (3,'中国','Zhōngguó','','Trung Quốc (tên nước)','Trung Quốc','丨 Cổn; 囗 Vi',1),
 (3,'法国','Fǎguó','','Pháp (tên nước)','Pháp Quốc','氵 Thủy; 囗 Vi',1),
 (3,'中文','Zhōngwén','','tiếng Trung Quốc','Trung văn','丨 Cổn; 文 Văn',1),
 (3,'泰国','Tàiguó','','Thái Lan (tên nước)','Thái Quốc','氺 Thủy; 囗 Vi',1),
]

# Dialogues: tokens joined by "|" so a word can be blanked out in the cloze exercise.
D = [
 dict(id='1-1', l=1, n=1, title='AI小语，你好！', ctx='Ngày đầu tiên đi học, Vương Nhất Phi chào trợ giảng AI Tiểu Ngữ trong văn phòng.', lines=[
  ('王一飞','AI|小语|，|你好|！','AI Xiǎoyǔ, nǐ hǎo!','Xin chào AI Tiểu Ngữ!'),
  ('小语','王老师|，|你好|！','Wáng lǎoshī, nǐ hǎo!','Chào cô Vương!')]),
 dict(id='1-2', l=1, n=2, title='大家好！', ctx='Ngày đầu tiên đi học, các bạn học sinh học cách chào hỏi tại lớp.', lines=[
  ('王一飞','大家|好|！','Dàjiā hǎo!','Chào cả lớp!'),
  ('学生们','老师|，|您|好|！','Lǎoshī, nín hǎo!','Chào cô ạ!'),
  ('小语','你们|好|！','Nǐmen hǎo!','Chào các bạn!'),
  ('学生们','你好|，|小语|！','Nǐ hǎo, Xiǎoyǔ!','Chào Tiểu Ngữ!')]),
 dict(id='1-3', l=1, n=3, title='谢谢！再见！', ctx='Các bạn học sinh học các mẫu câu cảm ơn và tạm biệt trong lớp học.', lines=[
  ('学生们','谢谢|！','Xièxie!','Cảm ơn bạn!'),
  ('小语','不客气|！','Bú kèqi!','Đừng khách sáo!'),
  ('王一飞','同学|们|，|再见|！','Tóngxuémen, zàijiàn!','Tạm biệt các em!'),
  ('学生们','老师|，|再见|！','Lǎoshī, zàijiàn!','Tạm biệt cô ạ!')]),
 dict(id='2-1', l=2, n=1, title='你叫什么名字？', ctx='Vương Nhất Phi đang làm quen với học sinh trong lớp học.', lines=[
  ('王一飞','请问|，|你|叫|什么|名字|？','Qǐngwèn, nǐ jiào shénme míngzi?','Xin hỏi, em tên là gì?'),
  ('陈天中','我|叫|陈天中|。','Wǒ jiào Chén Tiānzhōng.','Em tên là Trần Thiên Trung ạ.')]),
 dict(id='2-2', l=2, n=2, title='对不起！没关系！', ctx='Trần Thiên Trung nhầm Bạch Gia Nguyệt với người khác khi chào hỏi trong khuôn viên trường.', lines=[
  ('陈天中','你好|，|安妮|！','Nǐ hǎo, Ānnī!','Chào Annie!'),
  ('白家月','你好|，|陈天中|！|我|不|是|安妮|，|我|是|白家月|。','Nǐ hǎo, Chén Tiānzhōng! Wǒ bú shì Ānnī, wǒ shì Bái Jiāyuè.','Chào Trần Thiên Trung! Mình không phải là Annie, mình là Bạch Gia Nguyệt.'),
  ('陈天中','对不起|！','Duìbuqǐ!','Xin lỗi bạn!'),
  ('白家月','没关系|！','Méi guānxi!','Không sao đâu!')]),
 dict(id='2-3', l=2, n=3, title='很高兴认识你', ctx='Lý Văn và Bạch Gia Nguyệt lần đầu gặp nhau trong khuôn viên trường.', lines=[
  ('李文','你好|！|我|叫|李文|。','Nǐ hǎo! Wǒ jiào Lǐ Wén.','Chào bạn! Mình tên là Lý Văn.'),
  ('白家月','你好|！|我|叫|白家月|。','Nǐ hǎo! Wǒ jiào Bái Jiāyuè.','Xin chào! Mình tên là Bạch Gia Nguyệt.'),
  ('李文','很|高兴|认识|你|。','Hěn gāoxìng rènshi nǐ.','Rất vui được làm quen với bạn.'),
  ('白家月','认识|你|我|也|很|高兴|。','Rènshi nǐ wǒ yě hěn gāoxìng.','Mình cũng rất vui được làm quen với bạn.')]),
 dict(id='3-1', l=3, n=1, title='我是中国人', ctx='Lý Văn và Bạch Gia Nguyệt tiếp tục trò chuyện trong khuôn viên trường.', lines=[
  ('李文','我|是|中国|人|。','Wǒ shì Zhōngguó rén.','Mình là người Trung Quốc.'),
  ('白家月','我|是|法国|人|。|我|的|中文|老师|也|是|中国|人|。','Wǒ shì Fǎguó rén. Wǒ de Zhōngwén lǎoshī yě shì Zhōngguó rén.','Mình là người Pháp. Giáo viên tiếng Trung Quốc của mình cũng là người Trung Quốc.')]),
 dict(id='3-2', l=3, n=2, title='这是谁？', ctx='Sau giờ học, Annie xem ảnh trên điện thoại của Trần Thiên Trung.', lines=[
  ('安妮','这|是|谁|？','Zhè shì shéi?','Đây là ai vậy?'),
  ('陈天中','这|是|我|女朋友|。','Zhè shì wǒ nǚpéngyou.','Đây là bạn gái mình.'),
  ('安妮','你|女朋友|是|哪|国|人|？','Nǐ nǚpéngyou shì nǎ guó rén?','Bạn gái của bạn là người nước nào?'),
  ('陈天中','她|也|是|泰国|人|。','Tā yě shì Tàiguó rén.','Cô ấy cũng là người Thái Lan.')]),
 dict(id='3-3', l=3, n=3, title='喂，一飞！', ctx='Vương Nhất Tuyết gọi video cho Vương Nhất Phi.', lines=[
  ('王一雪','喂|，|一飞|！','Wèi, Yīfēi!','A lô, Nhất Phi à!'),
  ('王一飞','姐姐|！','Jiějie!','Vâng, chị!'),
  ('王一雪','你|工作|还|忙|吗|？','Nǐ gōngzuò hái máng ma?','Công việc của em vẫn bận lắm à?'),
  ('王一飞','对|，|还|很|忙|。|你|也|很|忙|吗|？','Duì, hái hěn máng. Nǐ yě hěn máng ma?','Vâng, vẫn rất bận. Chị cũng bận lắm phải không?'),
  ('王一雪','我|不|太|忙|。|我们|很|想|你|。','Wǒ bú tài máng. Wǒmen hěn xiǎng nǐ.','Chị không bận lắm. Mọi người đều rất nhớ em.'),
  ('王一飞','我|也|想|你们|。','Wǒ yě xiǎng nǐmen.','Em cũng nhớ mọi người.')]),
]

# Examples for words that never appear as their own token in a dialogue (taken from other parts of the lesson).
X = {
 '学生': dict(tk='我|是|学生|。'.split('|'), p='Wǒ shì xuéshēng.', v='Mình là học sinh.', ref='Bài 2 · Lớp học của Tiểu Ngữ'),
 '没事': dict(tk='没事|没事|！'.split('|'), p='Méishì méishì!', v='Không sao, không sao!', ref='Bài 2 · Tiểu Ngữ giúp sức'),
}

SPK = {'王一飞':'Wáng Yīfēi','小语':'Xiǎoyǔ','学生们':'xuéshēngmen','陈天中':'Chén Tiānzhōng','白家月':'Bái Jiāyuè','李文':'Lǐ Wén','安妮':'Ānnī','王一雪':'Wáng Yīxuě'}

vocab = [dict(id=f'w{i+1}', l=a, h=b, p=c, t=d, m=e, hv=f, r=g, pn=h) for i,(a,b,c,d,e,f,g,h) in enumerate(V)]
dlg = [dict(id=x['id'], l=x['l'], n=x['n'], title=x['title'], ctx=x['ctx'],
            lines=[dict(s=s, tk=t.split('|'), p=p, v=v) for s,t,p,v in x['lines']]) for x in D]

# sanity: every dialogue joined text
for d in dlg:
    for ln in d['lines']:
        assert all(ln['tk']), ln
data = dict(v=vocab, d=dlg, spk=SPK, x=X)
json.dump(data, open(os.path.join(ROOT,'tools','data.json'),'w'), ensure_ascii=False, separators=(',',':'))

# stroke data for every CJK character used
chars = sorted({c for w in vocab for c in w['h']} | {c for d in dlg for l in d['lines'] for t in l['tk'] for c in t} )
chars = [c for c in chars if '一' <= c <= '鿿']
strokes = {}
missing = []
for c in chars:
    f = os.path.join(HW, c + '.json')
    if os.path.exists(f):
        strokes[c] = json.load(open(f))
    else:
        missing.append(c)
json.dump(strokes, open(os.path.join(ROOT,'strokes.json'),'w'), ensure_ascii=False, separators=(',',':'))
print(len(vocab), 'words', len(dlg), 'dialogues', len(chars), 'chars', 'missing', missing)


# build index.html from the template
tpl = open(os.path.join(ROOT, 'tools', 'page.template.html')).read()
page = tpl.replace('__DATA__', json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'))
open(os.path.join(ROOT, 'index.html'), 'w').write(page)
print('index.html written')
