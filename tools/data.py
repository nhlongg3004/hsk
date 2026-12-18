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
 dict(id='4-1', l=4, n=1, title='一飞忙吗？', ctx='Lưu Minh và Vương Nhất Tuyết đang trò chuyện ở trong nhà.', lines=[
  ('刘明','一飞|忙|吗|？','Yīfēi máng ma?','Nhất Phi có bận không?'),
  ('王一雪','她|很|忙|。','Tā hěn máng.','Dì ấy rất bận.'),
  ('刘明','她|有|多少|个|学生|？','Tā yǒu duōshao gè xuéshēng?','Dì ấy có bao nhiêu học sinh?'),
  ('王一雪','她|有|二|十|个|学生|。','Tā yǒu èrshí gè xuéshēng.','Dì ấy có hai mươi học sinh.')]),
 dict(id='4-2', l=4, n=2, title='我有两个哥哥', ctx='Vương Nhất Tuyết và Dương Đồng Lạc trò chuyện với nhau trong giờ nghỉ ở công ty.', lines=[
  ('王一雪','我|有|两|个|哥哥|，|你|呢|？','Wǒ yǒu liǎng gè gēge, nǐ ne?','Chị có hai anh trai. Em thì sao?'),
  ('杨同乐','我|没有|哥哥|。','Wǒ méiyǒu gēge.','Em không có anh trai.'),
  ('王一雪','你|家|有|几|口|人|？','Nǐ jiā yǒu jǐ kǒu rén?','Nhà em có mấy người?'),
  ('杨同乐','我|家|有|四|口|人|，|爸爸|、|妈妈|、|妹妹|和|我|。','Wǒ jiā yǒu sì kǒu rén, bàba, māma, mèimei hé wǒ.','Nhà em có bốn người: bố, mẹ, em gái và em.')]),
 dict(id='4-3', l=4, n=3, title='这是您儿子吗？', ctx='Khi Vương Nhất Tuyết đang đi cùng con trai trên phố thì tình cờ gặp Dương Đồng Lạc.', lines=[
  ('杨同乐','这|是|您|儿子|吗|？','Zhè shì nín érzi ma?','Đây là con trai chị phải không?'),
  ('王一雪','是|的|。|我|有|两|个|孩子|，|一|个|儿子|，|一|个|女儿|。','Shì de. Wǒ yǒu liǎng gè háizi, yí gè érzi, yí gè nǚ’ér.','Đúng vậy. Chị có hai con, một con trai và một con gái.'),
  ('杨同乐','您|儿子|几|岁|？','Nín érzi jǐ suì?','Con trai chị mấy tuổi rồi?'),
  ('王一雪','他|今年|五|岁|。','Tā jīnnián wǔ suì.','Cháu năm nay năm tuổi.'),
  ('杨同乐','您|女儿|多|大|？','Nín nǚ’ér duō dà?','Con gái chị bao nhiêu tuổi?'),
  ('王一雪','她|今年|十|二|。','Tā jīnnián shí’èr.','Cháu năm nay mười hai tuổi.')]),
]

# Examples for words that never appear as their own token in a dialogue (taken from other parts of the lesson).
X = {
 '学生': dict(tk='我|是|学生|。'.split('|'), p='Wǒ shì xuéshēng.', v='Mình là học sinh.', ref='Bài 2 · Lớp học của Tiểu Ngữ'),
 '没事': dict(tk='没事|没事|！'.split('|'), p='Méishì méishì!', v='Không sao, không sao!', ref='Bài 2 · Tiểu Ngữ giúp sức'),
 '零': dict(tk='二|百|零|八'.split('|'), p='èrbǎi líng bā', v='208: hai trăm lẻ tám', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '一': dict(tk='她|有|一|个|姐姐|。'.split('|'), p='Tā yǒu yí ge jiějie.', v='Cô ấy có một người chị gái.', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '三': dict(tk='三|十|三'.split('|'), p='sānshísān', v='33: ba mươi ba', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '四': dict(tk='四|十|四'.split('|'), p='sìshísì', v='44: bốn mươi bốn', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '五': dict(tk='五|十|五'.split('|'), p='wǔshíwǔ', v='55: năm mươi lăm', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '六': dict(tk='六|十|六'.split('|'), p='liùshíliù', v='66: sáu mươi sáu', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '七': dict(tk='七|十|七'.split('|'), p='qīshíqī', v='77: bảy mươi bảy', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '八': dict(tk='八|十|八'.split('|'), p='bāshíbā', v='88: tám mươi tám', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '九': dict(tk='九|百|九|十|九'.split('|'), p='jiǔbǎi jiǔshíjiǔ', v='999: chín trăm chín mươi chín', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '百': dict(tk='一|百|二|十|二'.split('|'), p='yìbǎi èrshí’èr', v='122: một trăm hai mươi hai', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '千': dict(tk='一|千|五|百|二|十|八'.split('|'), p='yìqiān wǔbǎi èrshíbā', v='1528: một nghìn năm trăm hai mươi tám', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
 '孩子': dict(tk='我|有|两|个|孩子|。'.split('|'), p='Wǒ yǒu liǎng gè háizi.', v='Chị có hai con.', ref='Bài 4 · Tựa bài'),
 '两': dict(tk='两|个|人'.split('|'), p='liǎng gè rén', v='hai người', ref='Bài 4 · Lớp học của Tiểu Ngữ'),
}


# Memory tips (mẹo nhớ) per word, written for Vietnamese learners.
M = {
 '你好': '你 = người (亻) + 尔, chữ cổ nghĩa là "ngươi". 好 = phụ nữ (女) bế con (子): có mẹ có con là điều tốt, nên chào nhau là chúc điều tốt.',
 '大家': '大 là người dang rộng hai tay: to lớn. 家 là mái nhà (宀) có con lợn (豕): nhà có gia súc là nhà ấm no. Cả "đại gia đình" = mọi người.',
 '好': 'Phụ nữ (女) có con (子) là điều tốt đẹp, nên 好 nghĩa là tốt, khỏe.',
 '学生': '学: đứa trẻ (子) ngồi dưới mái trường (冖), phía trên là bàn tay đang chỉ dạy. 生: mầm cây nhú lên khỏi mặt đất, nghĩa là sinh ra. Người đang học = học sinh.',
 '们': 'Người (亻) đứng bên cánh cửa (门): cả đoàn người đi qua cửa, nên 们 chỉ số nhiều. 门 cũng gợi âm men.',
 '老师': '老 là ông già tóc dài chống gậy, lưng còng: người lớn tuổi. 师 là người thầy đứng cạnh tấm khăn treo (帀). Người lớn tuổi, nhiều kinh nghiệm làm thầy.',
 '您': '"Bạn" (你) đặt trên trái tim (心): người mình kính trọng, nên 您 là cách gọi trang trọng.',
 '你们': '你 (bạn) + 们 (số nhiều) = các bạn. Cứ thêm 们 sau đại từ là thành số nhiều: 我们, 你们.',
 '谢谢': 'Lời nói (讠) + thân mình (身) + bàn tay (寸): cúi người, chắp tay nói lời cảm ơn. Cảm ơn thì nói hai lần.',
 '不客气': '客 là người bước tới (夂) mở miệng (口) dưới mái nhà (宀): khách. 气 là làn hơi bốc lên. "Đừng làm khách" = không có gì, đừng khách sáo.',
 '同学': '同: cùng ở trong một khung (冂), chung một miệng (口), nghĩa là cùng. Cùng (同) học (学) = bạn học.',
 '再见': '再: thêm một nét ngang (一) nữa, nghĩa là "lại". 见: con mắt (目) đặt trên đôi chân (儿), đi để nhìn thấy. Lại gặp = tạm biệt.',
 '有': 'Bàn tay (𠂇) cầm miếng thịt (月, vốn là 肉): trong tay có thịt là có. Phủ định của 有 là 没有, không dùng 不有.',
 '多少': '多 là hai chữ 夕 (buổi tối) chồng lên nhau: nhiều. 少 là chữ 小 (nhỏ) thêm nét phẩy: ít. "Nhiều hay ít?" = bao nhiêu.',
 '个': 'Một người (人) đứng thẳng (丨): đếm từng cái, từng người. 个 là lượng từ dùng được với nhiều danh từ nhất: 一个人, 两个学生.',
 '零': 'Bộ mưa (⻗) ở trên: những hạt mưa lác đác rơi xuống, gần như không có gì, nên 零 là số không.',
 '一': 'Một nét ngang là một. Đứng trước thanh 4 đọc yí (一个 yí ge), trước thanh 1, 2, 3 đọc yì.',
 '二': 'Hai nét ngang là hai, nét dưới dài hơn. Đếm số và số thứ tự dùng 二, trước lượng từ dùng 两.',
 '三': 'Ba nét ngang là ba, nét giữa ngắn nhất, nét dưới dài nhất.',
 '四': 'Căn phòng (囗) có bốn bức tường, bên trong là hai chân bàn: bốn.',
 '五': 'Hai nét ngang là trời và đất, ở giữa là nét đan chéo: năm hành (ngũ hành) giao nhau giữa trời đất.',
 '六': 'Trông như một mái nhà có chóp (亠) và hai cột đỡ (八): số sáu.',
 '七': 'Giống số 7 viết lộn ngược: một nét ngang và một nét cong móc.',
 '八': 'Hai nét tách xa nhau như số 8 bị chia đôi, hoặc như cái bát úp.',
 '九': 'Giống số 9 viết nghiêng: nét phẩy và nét ngang gập cong ra sau.',
 '十': 'Dấu cộng (+): đủ mười là tròn một chục. 十 đứng sau số là hàng chục: 二十 = 20.',
 '百': 'Một (一) trên chữ trắng (白): một trăm. Hán Việt Bách, như bách khoa, bách hóa.',
 '千': 'Chữ 十 có thêm nét phẩy trên đầu: nghìn. Hán Việt Thiên, như thiên niên kỷ = nghìn năm.',
 '两': 'Hai người (人人) đứng dưới một mái: hai. Dùng 两 trước lượng từ: 两个人, không nói 二个人.',
 '孩子': '孩 = đứa trẻ (子) + 亥 (gợi âm hài). 子 cũng là con. Hai chữ đều có "con" (子) nên 孩子 là con cái, trẻ con. Chữ 子 ở đây đọc thanh nhẹ: háizi.',
 '哥哥': 'Hai chữ 可 (có thể) chồng lên nhau: anh trai việc gì cũng "có thể" giúp em. Tên người thân hay lặp hai lần: 哥哥, 姐姐, 妹妹, 爸爸, 妈妈.',
 '呢': 'Cái miệng (口) + 尼 (âm ní, như trong 安妮): mở miệng hỏi lại "còn bạn thì sao?". Cấu trúc A…，B呢？: 我是学生，你呢？',
 '没有': '没 (không) + 有 (có) = không có. Phủ định của 有 luôn là 没有, không bao giờ nói 不有.',
 '家': 'Mái nhà (宀) có con lợn (豕): nhà có gia súc là nhà ấm no. Đứng riêng là nhà, gia đình; ghép với 大 thành 大家 (mọi người).',
 '几': 'Trông như cái bàn nhỏ hai chân. 几 hỏi số lượng ít (thường dưới 10) và phải có lượng từ theo sau: 几口人, 几个, 几岁.',
 '口': 'Cái miệng: mỗi người trong nhà là một miệng ăn, nên đếm người trong gia đình dùng 口: 我家有四口人.',
 '爸爸': 'Chữ 父 (cha) ở trên + 巴 gợi âm bā. Gặp bộ 父 là nghĩ đến bố.',
 '妈妈': 'Bộ nữ (女) + con ngựa (马, âm mǎ): mẹ. Giống chữ 吗 (口 + 马), chỉ đổi bộ 口 thành 女.',
 '妹妹': 'Bộ nữ (女) + 未 (chưa): cô gái chưa lớn, tức em gái. 姐姐 là chị, 妹妹 là em.',
 '和': 'Cây lúa (禾) và cái miệng (口): có lúa ăn thì mọi người hòa thuận, cùng nhau. 和 nối hai danh từ: 爸爸和妈妈, không dùng để nối hai câu.',
 '儿子': '儿 là đứa trẻ, 子 là con: con trai. Chữ 子 ở đây đọc thanh nhẹ: érzi.',
 '女儿': 'Đứa trẻ (儿) là con gái (女): con gái. Ngược với 儿子 (con trai).',
 '岁': 'Núi (山) ở trên, buổi tối (夕) ở dưới: qua bao nhiêu đêm, bao nhiêu núi là bấy nhiêu tuổi. Hán Việt Tuế, như "tuế nguyệt".',
 '他': 'Người (亻) + 也: anh ấy. Đổi 亻 thành 女 là 她 (cô ấy), thành 宀 là 它 (nó). Cả ba đều đọc tā.',
 '今年': '今 (bây giờ, như trong 今天) + 年 (năm) = năm nay. 今天 là hôm nay, 今年 là năm nay.',
 '多': 'Hai buổi tối (夕) chồng lên nhau: nhiều. 多 + tính từ để hỏi mức độ: 多大 (bao nhiêu tuổi), 多少 (bao nhiêu).',
 '大': 'Người dang rộng hai tay: lớn. Khi hỏi tuổi người trên 10 tuổi dùng 多大: 您女儿多大？',
 '小语': '小: nét móc ở giữa, hai bên là hai hạt nhỏ: nhỏ. 语: lời nói (讠) của ta (吾): ngôn ngữ. "Ngôn ngữ nhỏ" là tên cô trợ giảng AI Tiểu Ngữ.',
 '王老师': 'Cách nhớ truyền thống: 王 có ba nét ngang là trời, người, đất, nối bằng một nét sổ, đó là vua. Họ Vương + 老师 = cô Vương.',
 '请问': '请: lời nói (讠) lịch sự để mời. 问: cái miệng (口) đứng trong cửa (门) để hỏi. Mời hỏi = xin hỏi.',
 '你': 'Người (亻) + 尔 (chữ cổ nghĩa là "ngươi"): người đối diện mình, là bạn.',
 '叫': 'Cái miệng (口) đang mở to gọi người khác: gọi, tên là.',
 '什么': '什 = người (亻) + số mười (十). Hỏi "người thứ mười là ai, là gì?" để nhớ 什么 = cái gì.',
 '名字': '名: trời tối (夕) không thấy mặt, phải mở miệng (口) gọi tên. 字: đứa trẻ (子) dưới mái nhà (宀) học chữ. Tên = 名字.',
 '我': 'Bàn tay (手) cầm ngọn giáo (戈) để tự vệ cho chính mình: tôi.',
 '不': 'Nét ngang trên cùng như mặt đất chặn mầm cây bên dưới, mầm không mọc lên được: không.',
 '是': 'Mặt trời (日) ở trên chiếu xuống, mọi thứ bên dưới hiện rõ đúng như nó vốn là: là.',
 '对不起': '对 là đúng, đối diện. 起 là đứng dậy (走 đi + 己 bản thân). "Không dám đứng lên đối diện" = xin lỗi.',
 '没关系': '没: chìm dưới nước (氵), không còn gì. 关: cánh cửa cài then. 系: sợi tơ (糸) buộc lại. "Không có ràng buộc gì" = không sao.',
 '没事': '没 = không có, 事 = việc, chuyện. Không có chuyện gì = không sao.',
 '很': 'Bước chân (彳) cứ đi mãi không dừng, mức độ rất cao: rất. 艮 bên phải gợi âm hěn.',
 '高兴': '高 trông như tòa tháp nhiều tầng: cao. 兴: ba nét trên như tia vui bắn lên. Tâm trạng lên cao = vui vẻ.',
 '认识': '认: nói chuyện (讠) với người (人) để nhận ra họ. 识: phải nói (讠) mới biết. Nhận ra và biết = quen biết.',
 '也': '也 là chữ 他 (anh ấy) bỏ bộ người: "anh ấy cũng vậy", nên 也 = cũng.',
 '陈天中': '陈: bộ 阝 (gò đất) + 东 (phía đông). 天 = người (大) với bầu trời (一) trên đầu. 中 = mũi tên xuyên qua chính giữa (口).',
 '白家月': '白: mặt trời (日) có tia sáng (丿): trắng. 家: mái nhà có con lợn. 月: hình mặt trăng khuyết.',
 '安妮': '安: người phụ nữ (女) ở dưới mái nhà (宀) thì bình an. 妮 cũng có bộ 女, hay dùng cho tên con gái.',
 '李文': '李: cây (木) có quả cho trẻ con (子) ăn: cây mận. 文: người có hoa văn trên ngực: văn.',
 '人': 'Hình người đang bước đi, nhìn nghiêng thấy hai chân.',
 '的': 'Cái muôi (勺) màu trắng (白) là "của" tôi: 的 đứng giữa người sở hữu và vật.',
 '这': 'Bước đi (辶) tới đây: này, đây.',
 '谁': 'Nghe tiếng nói (讠) mà không thấy người, như tiếng chim (隹) ríu rít: ai vậy?',
 '女朋友': '女: người phụ nữ khoanh tay. 朋: hai chữ 月 đứng sánh vai. 友: hai bàn tay bắt nhau. Bạn là con gái = bạn gái.',
 '哪': 'Cái miệng (口) hỏi "cái nào kia" (那): nào? 哪 khác 那 ở bộ 口.',
 '国': 'Đường biên giới bao quanh (囗), bên trong giữ viên ngọc quý (玉): đất nước.',
 '她': 'Bộ nữ (女) + 也: cô ấy. Đổi 女 thành 亻 là 他 (anh ấy).',
 '喂': 'Bộ khẩu (口): mở miệng gọi "a lô".',
 '姐姐': 'Bộ nữ (女) + 且: chị gái. Gọi thân mật thì lặp hai lần.',
 '工作': '工 giống cây thước của thợ: công việc. 作: người (亻) đang làm. Người dùng thước làm việc = công việc.',
 '还': '"Không (不) chịu bước đi (辶)" nên vẫn còn ở đó: vẫn.',
 '忙': 'Trái tim (忄) như bị mất (亡) vì quá nhiều việc: bận.',
 '吗': 'Cái miệng (口) + con ngựa (马, âm mǎ): cuối câu hỏi "…ma?".',
 '对': 'Bàn tay (又) cầm thước đo (寸) cho đúng: đúng.',
 '太': '大 là to, thêm một chấm nữa là to hơn cả to: quá, lắm.',
 '我们': '我 (tôi) + 们 (số nhiều) = chúng tôi, chúng ta.',
 '想': '相 (cây 木 và con mắt 目: nhìn kỹ) đặt trên trái tim (心): trong tim hiện ra hình ảnh người ấy, nghĩa là nhớ.',
 '中国': 'Nước (国) ở giữa (中): Trung Quốc.',
 '法国': '法 (fǎ) gần với âm "France". Nước + 国 = Pháp.',
 '中文': 'Chữ, văn (文) của Trung Quốc (中): tiếng Trung.',
 '泰国': '泰 (thái, bình yên) + 国 (nước): Thái Lan.',
}

# ---- From the teacher's lesson slides (bài giảng 第一课, 第二课, 第三课) ----
# Corrections and additions to word entries.
PATCH = {
 '你好': dict(hv='Nhĩ hảo (hiếu)'),
 '您': dict(hv='Nâm (bài giảng ghi: Nể)'),
 '是': dict(m='là, phải', r='日 Nhật; 疋 Sơ'),
 '名字': dict(r='夕 Tịch; 口 Khẩu; 宀 Miên; 子 Tử'),
 '什么': dict(r='亻 Nhân đứng; 厶 Tư'),
 '没关系': dict(hv='Một (Mạt) quan hệ'),
 '没事': dict(hv='Một (Mạt) sự'),
 '认识': dict(r='讠 Ngôn; 人 Nhân'),
 '还': dict(m='vẫn, vẫn còn'),
 '忙': dict(r='忄 Tâm đứng; 亡 Vong'),
 '太': dict(m='quá, lắm, cực kỳ'),
 '想': dict(m='nhớ; còn có nghĩa: muốn', r='木 Mộc; 目 Mục; 心 Tâm'),
 '我们': dict(r='戈 Qua (我 = 手 tay + 戈 giáo); 亻 Nhân đứng'),
}
TIP_PATCH = {
 '请问': '请: lời nói (讠) trong sáng như màu xanh (青), dùng lời chân thành để mời, đề nghị. 问: cái miệng (口) đứng trong cửa (门) để hỏi. Mời hỏi = xin hỏi.',
 '很': '彳 vốn là hình nửa bên trái của ngã tư đường: bước đi mãi không dừng, mức độ rất cao, nên 很 = rất. 艮 bên phải gợi âm hěn.',
 '高兴': '高 trông như tòa tháp nhiều tầng: cao. 兴: bộ Bát (八) ở dưới như đôi chân nhảy cẫng lên vì vui. Tâm trạng lên cao = vui vẻ.',
 '对': 'Hai bàn tay (又) đặt đối xứng + thước đo (寸): hợp, cân đối, chính xác, nên 对 = đúng.',
 '忙': 'Trái tim, tâm trí (忄) như bị mất đi (亡) vì quá nhiều việc, không lúc nào nghỉ: bận.',
}
# Teacher's example phrases and sentences per word: [Chinese, pinyin, Vietnamese]
T = {
 '你好': [['你好，王老师！','Nǐ hǎo, Wáng lǎoshī!','Chào cô Vương!'],['同学，你好！','Tóngxué, nǐ hǎo!','Chào bạn!']],
 '王老师': [['你好，王老师！','Nǐ hǎo, Wáng lǎoshī!','Chào cô Vương!']],
 '您': [['老师，您好！','Lǎoshī, nín hǎo!','Em chào cô ạ!'],['您去哪儿？','Nín qù nǎr?','Ông/bà đi đâu ạ?']],
 '谢谢': [['A：谢谢！ B：不客气！','Xièxie! Bú kèqi!','Cảm ơn! Không có gì!']],
 '不客气': [['A：谢谢！ B：不客气！','Xièxie! Bú kèqi!','Cảm ơn! Không có gì!']],
 '你': [['你好！','Nǐ hǎo!','Chào bạn!'],['你是谁？','Nǐ shì shéi?','Bạn là ai vậy?']],
 '叫': [['她的名字叫什么？','Tā de míngzi jiào shénme?','Tên của cô ấy là gì vậy?'],['我的猫叫Coco。','Wǒ de māo jiào Coco.','Con mèo của tôi tên là Coco.']],
 '什么': [['这是什么？','Zhè shì shénme?','Đây là cái gì?'],['他什么时候来？','Tā shénme shíhou lái?','Anh ấy khi nào đến?']],
 '我': [['我是学生。','Wǒ shì xuéshēng.','Tôi là học sinh.'],['我也去。','Wǒ yě qù.','Tôi cũng đi.']],
 '很': [['很好 · 很高兴','hěn hǎo · hěn gāoxìng','rất tốt · rất vui'],['我很好。','Wǒ hěn hǎo.','Tôi rất khỏe.'],['我们很高兴。','Wǒmen hěn gāoxìng.','Chúng tôi rất vui.']],
 '高兴': [['很高兴 · 不高兴','hěn gāoxìng · bù gāoxìng','rất vui · không vui'],['很高兴认识你。','Hěn gāoxìng rènshi nǐ.','Rất vui được làm quen với bạn.'],['你为什么不高兴？','Nǐ wèishénme bù gāoxìng?','Sao bạn không vui?']],
 '认识': [['认识他 · 不认识','rènshi tā · bú rènshi','quen anh ấy · không quen'],['A：你认识他吗？ B：我不认识他。','Nǐ rènshi tā ma? Wǒ bú rènshi tā.','Bạn biết anh ấy không? Tôi không quen anh ấy.']],
 '也': [['我也很高兴。','Wǒ yě hěn gāoxìng.','Tôi cũng rất vui.'],['你也认识她？','Nǐ yě rènshi tā?','Bạn cũng quen cô ấy à?']],
 '人': [['人们 · 一个人','rénmen · yí ge rén','mọi người · một mình'],['他是一个好人。','Tā shì yí ge hǎo rén.','Anh ấy là một người tốt.'],['你认识这个人吗？','Nǐ rènshi zhège rén ma?','Bạn có quen người này không?']],
 '的': [['我的老师 · 你的名字','wǒ de lǎoshī · nǐ de míngzi','giáo viên của tôi · tên của bạn'],['王老师是他的老师。','Wáng lǎoshī shì tā de lǎoshī.','Cô Vương là giáo viên của anh ấy.'],['你的名字很好。','Nǐ de míngzi hěn hǎo.','Tên của bạn rất hay.']],
 '这': [['这个 · 这里','zhège · zhèlǐ','cái này · ở đây'],['这是谁？','Zhè shì shéi?','Đây là ai?'],['这个人是我的同学。','Zhège rén shì wǒ de tóngxué.','Người này là bạn học của tôi.']],
 '姐姐': [['我姐姐 · 我的姐姐 · 一个姐姐','wǒ jiějie · wǒ de jiějie · yí ge jiějie','chị tôi · chị của tôi · một người chị'],['她姐姐是我的同学。','Tā jiějie shì wǒ de tóngxué.','Chị của cô ấy là bạn học của tôi.'],['他们没有姐姐。','Tāmen méiyǒu jiějie.','Họ không có chị gái.']],
 '工作': [['我的工作 · 有工作 · 没有工作','wǒ de gōngzuò · yǒu gōngzuò · méiyǒu gōngzuò','công việc của tôi · có việc làm · không có việc làm'],['你喜欢什么工作？','Nǐ xǐhuan shénme gōngzuò?','Bạn thích công việc gì?'],['他的工作很好。','Tā de gōngzuò hěn hǎo.','Công việc của anh ấy rất tốt.']],
 '忙': [['很忙 · 不忙 · 忙不忙','hěn máng · bù máng · máng bu máng','rất bận · không bận · có bận không'],['我的工作很忙。','Wǒ de gōngzuò hěn máng.','Công việc của tôi rất bận.'],['我今天不忙。','Wǒ jīntiān bù máng.','Hôm nay tôi không bận.']],
 '对': [['很对 · 不对 · 对不对','hěn duì · bú duì · duì bu duì','rất đúng · không đúng · đúng không'],['A：他是中国人吗？ B：对，他是中国人。','Tā shì Zhōngguó rén ma? Duì, tā shì Zhōngguó rén.','Anh ấy là người Trung Quốc à? Đúng, anh ấy là người Trung Quốc.']],
 '太': [['我姐姐太忙了。','Wǒ jiějie tài máng le.','Chị tôi bận quá.'],['太好了！','Tài hǎo le!','Tuyệt quá!']],
 '我们': [['我们是同学。','Wǒmen shì tóngxué.','Chúng tôi là bạn học.'],['我们一起去上班。','Wǒmen yìqǐ qù shàngbān.','Chúng tôi cùng nhau đi làm.']],
 '想': [['我想你了。','Wǒ xiǎng nǐ le.','Mình nhớ bạn rồi.'],['我很想她。','Wǒ hěn xiǎng tā.','Tôi rất nhớ cô ấy.']],
 '是': [['他不是越南人。','Tā bú shì Yuènán rén.','Anh ấy không phải người Việt Nam.']],
}
EXTRA = dict(
 ve=[
  dict(l=1, zh='妈种麻，我放马。马吃麻，妈骂马。', p='Mā zhòng má, wǒ fàng mǎ. Mǎ chī má, mā mà mǎ.', v='Mẹ trồng đay, tôi thả ngựa. Ngựa ăn đay, mẹ mắng ngựa.', note='Luyện đủ 4 thanh: mā (1) · má (2) · mǎ (3) · mà (4).'),
  dict(l=2, zh='七加一，再减一，加完减完等于几？加完减完还是七。', p='Qī jiā yī, zài jiǎn yī, jiāwán jiǎnwán děngyú jǐ? Jiāwán jiǎnwán hái shì qī.', v='Bảy cộng một, lại trừ một, cộng xong trừ xong bằng mấy? Cộng xong trừ xong vẫn là bảy.', note='Phân biệt j, q, x và thanh 1 với thanh 3.'),
  dict(l=3, zh='四是四，十是十。十四是十四，四十是四十。', p='Sì shì sì, shí shì shí. Shísì shì shísì, sìshí shì sìshí.', v='Bốn là bốn, mười là mười. Mười bốn là mười bốn, bốn mươi là bốn mươi.', note='Phân biệt s và sh, thanh 2 và thanh 4.'),
 ],
 kn=[
  ['Chào buổi sáng','早！/ 早安！/ 早上好！','Zǎo! / Zǎo’ān! / Zǎoshang hǎo!','Chào! / Chào buổi sáng! / Chúc buổi sáng tốt lành!'],
  ['Bạn thân ngoài đường','你吃了吗？/ 吃了没？','Nǐ chī le ma? / Chī le méi?','Ăn cơm chưa? / Ăn chưa thế? (xã giao)'],
  ['Xã giao văn phòng','嗨！/ 哈喽！/ 忙着呢？','Hāi! / Hāluó! / Mángzhe ne?','Hi! / Hello! / Đang bận rộn gì đó à?'],
  ['Đồng nghiệp ra về','走了啊，明天见！/ 我先走了！','Zǒu le a, míngtiān jiàn! / Wǒ xiān zǒu le!','Tôi đi đây, mai gặp nhé! / Tôi đi trước đây nhé!'],
  ['Điện thoại / nhắn tin','拜拜！/ 回头见！','Báibái! / Huítóu jiàn!','Bye bye! (rất phổ biến) / Gặp lại sau nhé!'],
  ['Tiễn khách ra về','慢走！/ 路上小心！','Màn zǒu! / Lùshang xiǎoxīn!','Đi thong thả nhé! / Đi đường cẩn thận nhé!'],
 ],
 ht=[
  ['吃了吗？','Chī le ma?','Ăn cơm chưa?','还没呢，走吧！','Hái méi ne, zǒu ba!','Chưa nữa, đi thôi!'],
  ['干嘛呢？','Gànmá ne?','Đang làm gì đấy?','刷手机呢。','Shuā shǒujī ne.','Đang lướt điện thoại.'],
  ['吃这个？','Chī zhège?','Ăn cái này nhé?','行吧！','Xíng ba!','Thôi được rồi!'],
  ['不好意思！','Bù hǎoyìsi!','Ngại quá!','没事儿！','Méi shìr!','Không sao đâu!'],
  ['真的假的？','Zhēn de jiǎ de?','Thật hay đùa đấy?','真的！没骗你。','Zhēn de! Méi piàn nǐ.','Thật mà! Không lừa bạn đâu.'],
  ['还买吗？','Hái mǎi ma?','Còn mua nữa không?','算了，太贵了。','Suànle, tài guì le.','Thôi bỏ đi, đắt quá.'],
  ['快点，走了！','Kuài diǎn, zǒu le!','Nhanh lên, đi thôi!','来了来了！','Lái le lái le!','Tới liền đây!'],
  ['我先走了啊。','Wǒ xiān zǒu le a.','Tôi về trước đây nhé.','好，拜拜！','Hǎo, báibái!','Ừ, tạm biệt!'],
  ['怎么称呼？','Zěnme chēnghu?','Gọi bạn thế nào nhỉ?','叫我小美就行。','Jiào wǒ Xiǎo Měi jiù xíng.','Gọi tôi Tiểu Mỹ là được.'],
  ['你多大了？','Nǐ duō dà le?','Bạn bao nhiêu tuổi rồi?','我二十二，你呢？','Wǒ èrshí’èr, nǐ ne?','Tôi 22, còn bạn?'],
  ['忙啥呢？','Máng shá ne?','Đang bận gì đấy?','没忙啥，刚下班。','Méi máng shá, gāng xiàbān.','Không bận gì, vừa tan làm.'],
  ['看什么呢？','Kàn shénme ne?','Đang xem gì đấy?','看电影呢，挺好看的。','Kàn diànyǐng ne, tǐng hǎokàn de.','Đang xem phim, hay phết đấy.'],
 ],
 qg=[
  ['Châu Á','越南','Yuènán','Việt Nam','Việt Nam'],['Châu Á','中国','Zhōngguó','Trung Quốc','Trung Quốc'],['Châu Á','日本','Rìběn','Nhật Bản','Nhật Bản'],
  ['Châu Á','韩国','Hánguó','Hàn Quốc','Hàn Quốc'],['Châu Á','泰国','Tàiguó','Thái Lan','Thái Quốc'],['Châu Á','新加坡','Xīnjiāpō','Singapore','Tân Gia Ba'],
  ['Châu Á','印度','Yìndù','Ấn Độ','Ấn Độ'],['Châu Âu','英国','Yīngguó','Anh','Anh Quốc'],['Châu Âu','法国','Fǎguó','Pháp','Pháp Quốc'],
  ['Châu Mỹ','美国','Měiguó','Mỹ','Mỹ Quốc'],['Châu Mỹ','加拿大','Jiānádà','Canada','Gia Nã Đại'],['Châu Mỹ','巴西','Bāxī','Brazil','Ba Tây'],
 ],
)

SPK = {'刘明':'Liú Míng','杨同乐':'Yáng Tónglè','王一飞':'Wáng Yīfēi','小语':'Xiǎoyǔ','学生们':'xuéshēngmen','陈天中':'Chén Tiānzhōng','白家月':'Bái Jiāyuè','李文':'Lǐ Wén','安妮':'Ānnī','王一雪':'Wáng Yīxuě'}

vocab = [dict(id=f'w{i+1}', l=a, h=b, p=c, t=d, m=e, hv=f, r=g, pn=h) for i,(a,b,c,d,e,f,g,h) in enumerate(V)]
# Words added after the first release keep new ids (appended to V_ADDED) so saved
# progress stays attached to the right word; the list is then ordered by lesson.
V_ADDED = [
 (1,'小语','Xiǎoyǔ','','Tiểu Ngữ (tên trợ giảng AI trong bài)','Tiểu Ngữ','小 Tiểu; 讠 Ngôn',1),
 # Bài 4 · Bài khóa 1
 (4,'有','yǒu','đgt.','có','Hữu','𠂇 (bàn tay); 月 Nguyệt',0),
 (4,'多少','duōshao','đt.','bao nhiêu','Đa thiểu','夕 Tịch; 小 Tiểu',0),
 (4,'个','gè','lượng.','cái, con, người… (lượng từ dùng chung cho nhiều danh từ)','Cá','人 Nhân',0),
 # Bài 4 · Lớp học của Tiểu Ngữ: cách đọc số
 (4,'零','líng','số.','số 0','Linh','雨 Vũ',0),
 (4,'一','yī','số.','một, số 1','Nhất','一 Nhất',0),
 (4,'二','èr','số.','hai, số 2','Nhị','二 Nhị',0),
 (4,'三','sān','số.','ba, số 3','Tam','一 Nhất',0),
 (4,'四','sì','số.','bốn, số 4','Tứ','囗 Vi',0),
 (4,'五','wǔ','số.','năm, số 5','Ngũ','二 Nhị',0),
 (4,'六','liù','số.','sáu, số 6','Lục','八 Bát',0),
 (4,'七','qī','số.','bảy, số 7','Thất','一 Nhất',0),
 (4,'八','bā','số.','tám, số 8','Bát','八 Bát',0),
 (4,'九','jiǔ','số.','chín, số 9','Cửu','乙 Ất',0),
 (4,'十','shí','số.','mười, số 10','Thập','十 Thập',0),
 (4,'百','bǎi','số.','trăm','Bách','白 Bạch',0),
 (4,'千','qiān','số.','nghìn','Thiên','十 Thập',0),
 (4,'两','liǎng','số.','hai (dùng trước lượng từ)','Lưỡng','一 Nhất',0),
 # Bài 4 · Tựa bài (sách xếp vào từ mới của bài khóa 3)
 (4,'孩子','háizi','dt.','con, trẻ con, trẻ em','Hài tử','子 Tử',0),
 # Bài 4 · Bài khóa 2
 (4,'哥哥','gēge','dt.','anh trai','Ca ca','口 Khẩu',0),
 (4,'呢','ne','trợ.','thì sao (dùng ở cuối câu hỏi)','Ni','口 Khẩu',0),
 (4,'没有','méiyǒu','đgt.','không có','Một hữu','氵 Thủy; 月 Nguyệt',0),
 (4,'家','jiā','dt.','gia đình, nhà','Gia','宀 Miên',0),
 (4,'几','jǐ','đt.','mấy','Kỷ','几 Kỷ',0),
 (4,'口','kǒu','lượng.','chỉ người trong gia đình','Khẩu','口 Khẩu',0),
 (4,'爸爸','bàba','dt.','bố, ba','Ba ba','父 Phụ',0),
 (4,'妈妈','māma','dt.','mẹ','Ma ma','女 Nữ',0),
 (4,'妹妹','mèimei','dt.','em gái','Muội muội','女 Nữ',0),
 (4,'和','hé','liên.','và','Hòa','禾 Hòa; 口 Khẩu',0),
 # Bài 4 · Bài khóa 3
 (4,'儿子','érzi','dt.','con trai','Nhi tử','儿 Nhi; 子 Tử',0),
 (4,'女儿','nǚ’ér','dt.','con gái','Nữ nhi','女 Nữ; 儿 Nhi',0),
 (4,'岁','suì','lượng.','tuổi','Tuế','山 Sơn; 夕 Tịch',0),
 (4,'他','tā','đt.','anh ấy, cậu ấy, ông ấy…','Tha','亻 Nhân đứng',0),
 (4,'今年','jīnnián','dt.','năm nay','Kim niên','人 Nhân; 丿 Phiệt',0),
 (4,'多','duō','đt.','bao nhiêu (phó từ chỉ mức độ, như trong 多大)','Đa','夕 Tịch',0),
 (4,'大','dà','tt.','lớn (chỉ tuổi tác)','Đại','大 Đại',0),
]
vocab += [dict(id=f'w{len(V)+i+1}', l=a, h=b, p=c, t=d, m=e, hv=f, r=g, pn=h) for i,(a,b,c,d,e,f,g,h) in enumerate(V_ADDED)]
vocab.sort(key=lambda w: w['l'])
dlg = [dict(id=x['id'], l=x['l'], n=x['n'], title=x['title'], ctx=x['ctx'],
            lines=[dict(s=s, tk=t.split('|'), p=p, v=v) for s,t,p,v in x['lines']]) for x in D]

# sanity: every dialogue joined text
for d in dlg:
    for ln in d['lines']:
        assert all(ln['tk']), ln
for w in vocab:
    w.update(PATCH.get(w['h'], {}))
M.update(TIP_PATCH)
assert all(k in {w['h'] for w in vocab} for k in list(PATCH)+list(T)), 'unknown word in PATCH/T'
missing_tips=[w['h'] for w in vocab if w['h'] not in M]
assert not missing_tips, missing_tips
data = dict(v=vocab, d=dlg, spk=SPK, x=X, m=M, t=T, e=EXTRA)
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
