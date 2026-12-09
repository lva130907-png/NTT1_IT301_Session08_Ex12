# Phân tích và thiết kế: bỏ mọi bài của một ca sĩ

## 1. Input / Output

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title, artist)` | 3 chuỗi str | Chuỗi thông báo đã thêm bài | Vẫn thêm đúng khi dữ liệu có khoảng trắng, chữ thường |
| `count_by_artist(artist)` | Tên ca sĩ kiểu str | Số nguyên là số bài của ca sĩ | Trả về 0 nếu không có bài hoặc danh sách trống |
| `remove_by_artist(artist)` | Tên ca sĩ kiểu str | Chuỗi thông báo số bài đã bỏ | Trả về thông báo không có bài nếu không tìm thấy, kể cả danh sách trống |
| `to_lines()` | Không có | List các dòng bài hát được đánh số | Trả về list có dòng thông báo danh sách trống |

## 2. Giải pháp cho remove_by_artist

- Cần giữ hai con trỏ `current` và `previous` để duyệt danh sách
- Khi gỡ một node thì không tiến `previous`, chỉ chuyển `current` sang node tiếp theo vì node tiếp theo chưa được kiểm tra
- Nếu gỡ node đầu thì cập nhật `head = current.next`
- Nếu gỡ node ở giữa thì nối `previous.next = current.next`
- Nếu gỡ node cuối thì cập nhật `tail = previous`
- Nếu danh sách bị xóa hết thì đặt cả `head` và `tail` bằng None
- Sau khi duyệt cần đảm bảo `tail.next = None`

## 3. Chạy tay: bỏ các bài của Hoàng Lan trên ví dụ sáu bài

| Bước | Con trỏ duyệt đang ở | Node đang xét | Gỡ hay giữ | Danh sách sau bước này |
|---|---|---|---|---|
| 1 | ZM001 | ZM001 | Gỡ | ZM002 → ZM003 → ZM004 → ZM005 → ZM006 |
| 2 | ZM002 | ZM002 | Gỡ | ZM003 → ZM004 → ZM005 → ZM006 |
| 3 | ZM003 | ZM003 | Giữ | ZM003 → ZM004 → ZM005 → ZM006 |
| 4 | ZM004 | ZM004 | Gỡ | ZM003 → ZM005 → ZM006 |
| 5 | ZM005 | ZM005 | Giữ | ZM003 → ZM005 → ZM006 |
| 6 | ZM006 | ZM006 | Giữ | ZM003 → ZM005 → ZM006 |

Kết quả cuối cùng:

- head là ZM003
- tail là ZM006
- size bằng 3
- Thứ tự các bài còn lại được giữ nguyên

## 4. Mã giả của remove_by_artist

1. Chuẩn hóa tên ca sĩ cần xóa
2. Khởi tạo current = head, previous = None và count = 0
3. Duyệt danh sách khi current khác None
4. Lưu node tiếp theo vào next_node
5. Kiểm tra ca sĩ của node hiện tại
6. Nếu trùng tên ca sĩ:
   - Nếu previous là None thì cập nhật head
   - Nếu không thì nối previous.next với next_node
   - Nếu current là tail thì cập nhật tail = previous
   - Giảm size và tăng count
   - Chuyển current sang next_node, không chuyển previous
7. Nếu không trùng:
   - previous nhận current
   - current chuyển sang next_node
8. Kết thúc duyệt, cập nhật lại tail và xử lý trường hợp danh sách rỗng
9. Trả về thông báo theo số bài đã xóa

## 5. Big-O thời gian (n là số bài)

| Chức năng | Big-O | Lý do |
|---|---|---|
| `add_song` | O(1) | Thêm trực tiếp vào cuối bằng tail |
| `count_by_artist` | O(n) | Phải duyệt toàn bộ danh sách để đếm |
| `remove_by_artist` | O(n) | Chỉ duyệt danh sách một lần |
| `to_lines` | O(n) | Duyệt toàn bộ danh sách để tạo các dòng |

Cách tìm và bỏ một bài lặp lại nhiều lần tốn O(n²) trong trường hợp xấu nhất vì mỗi lần tìm phải duyệt danh sách, nếu cần bỏ nhiều bài thì phải tìm lại nhiều lần

Dùng một lần duyệt để bỏ tất cả bài của ca sĩ sẽ tiết kiệm thời gian hơn