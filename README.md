# Ôn tập HSK 1

Trang web ôn từ vựng và bài khóa cho giáo trình **New HSK 1 (HSK 3.0)**, hiện có bài 1 đến bài 4 (bài 4 tới bài khóa 1, phần cách đọc số và từ trong tựa bài): 73 từ và 10 bài khóa.

## Tính năng

- **Thẻ từ**: lật thẻ chữ → nghĩa, nghĩa → chữ, nghe → chữ. Ôn lặp lại ngắt quãng (Quên / Hơi nhớ / Nhớ rồi), mỗi ngày tối đa 12 từ mới. Có xem thứ tự nét và tự viết thử.
- **Trắc nghiệm**: 10 hoặc 20 câu, ưu tiên từ hay sai và từ đến hạn ôn.
- **Bài khóa**: 9 đoạn hội thoại, bật/tắt pinyin và tiếng Việt, nghe từng câu hoặc cả bài, luyện **Đọc mặt chữ** (ẩn pinyin, bật từng câu hoặc chạm từng từ khi bí), **Nhập vai** và **Điền từ**.
- **Mở rộng** (học sau): ví dụ thêm từ bài giảng của giáo viên, bài vè luyện phát âm, hội thoại thực tế, khẩu ngữ hằng ngày và tên các nước. Phần này không tính vào thẻ từ, trắc nghiệm hay tiến độ.
- **Bảng tổng hợp**: Hán tự, pinyin, bộ thủ, Hán Việt, nghĩa, chữ viết tay có đánh số thứ tự nét (bấm để xem viết và tập viết), mẹo nhớ chữ, câu ví dụ lấy từ bài khóa và tiến độ. Có thể bật/tắt từng cột, đánh dấu ☆ những từ hay quên và lọc ra nhóm "Hay quên" hoặc "Hay trả lời sai" để ôn riêng bằng thẻ hoặc trắc nghiệm. Có tìm kiếm, che cột để tự kiểm tra, sao chép sang Excel.

## Chạy trang

Trang gồm `index.html` và `strokes.json` (dữ liệu thứ tự nét), không cần cài đặt gì.

- **GitHub Pages**: vào *Settings → Pages*, chọn nhánh `main`, thư mục `/ (root)`. Trang sẽ có ở `https://<tên-tài-khoản>.github.io/hsk/`.
- **Trên máy**: mở bằng một web server tĩnh, ví dụ `python3 -m http.server`, rồi vào `http://localhost:8000`. Nếu mở trực tiếp file `index.html`, phần thứ tự nét sẽ không tải được.

Khi chạy ngoài Claude, tiến độ học được lưu trong trình duyệt (localStorage) và giọng đọc dùng giọng tiếng Trung có sẵn trên máy.

## Thêm bài mới

Dữ liệu từ vựng và bài khóa nằm trong `tools/data.py`. Từ mới thêm vào cuối danh sách `V_ADDED` để mã từ cũ không đổi và tiến độ đã lưu vẫn khớp. Sau khi thêm bài:

```bash
npm install --no-save hanzi-writer-data@2.0.1
python3 tools/data.py   # tạo lại strokes.json và index.html
```

## Nguồn và giấy phép

- Nội dung từ vựng và bài khóa lấy từ *Giáo trình New HSK 1* để phục vụ việc tự học. Phần mở rộng, một số chỉnh sửa nghĩa, bộ thủ và Hán Việt lấy từ bài giảng của giáo viên (dữ liệu `PATCH`, `T`, `EXTRA` trong `tools/data.py`).
- Thứ tự nét hiển thị bằng [Hanzi Writer](https://github.com/chanind/hanzi-writer) (MIT). Dữ liệu nét trong `strokes.json` lấy từ [hanzi-writer-data](https://github.com/chanind/hanzi-writer-data) / [Make Me A Hanzi](https://github.com/skishore/makemeahanzi), phát hành theo Arphic Public License, xem `licenses/ARPHICPL.TXT`.
