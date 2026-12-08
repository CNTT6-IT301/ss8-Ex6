# PHÂN TÍCH LỖI HÀM play_now

## 1. Số bài tăng thành 5 sau lần gọi đầu tiên

Dòng `playlist.add_first(code)` làm size tăng thêm 1. Trước đó, đoạn gỡ node `prev.next = prev.next.next` chỉ nối lại con trỏ mà không có lệnh `playlist.size -= 1` để bù. Gỡ 1 bài, thêm 1 bài nhưng size chỉ tăng nên thành 5.

## 2. Lần gọi thứ hai (ZM004 đang ở cuối)

Sau khi gỡ, `tail` vẫn trỏ tới node ZM004 cũ (node đã bị gỡ khỏi chuỗi). Cần thêm lệnh `playlist.tail = prev` ngay sau khi gỡ, khi node bị gỡ chính là tail (`prev.next` là `tail` trước khi gỡ). Khi đó `tail` lùi về node đứng trước (ZM002).

## 3. Lần gọi thứ ba (ZM004 đang ở đầu)

Không. Vòng `while` bắt đầu với `prev = head` và chỉ so sánh `prev.next.value`, tức là chỉ xét từ node thứ hai trở đi, không bao giờ xét `head`. Vì vậy không tìm thấy ZM004, vòng lặp kết thúc, rồi `add_first("ZM004")` vẫn chạy nên có hai bài ZM004.

## 4. Lần gọi với ZM999

Không có node nào có giá trị ZM999 nên không có lần `break`. Vòng `while` chạy đến khi `prev.next is None` (prev là node cuối) rồi tự kết thúc. Sau vòng lặp, hàm không kiểm tra đã tìm thấy hay chưa nên vẫn chạy `add_first("ZM999")` và `return True` vô điều kiện.

## 5. ZM005 không xuất hiện

Sau lần gọi thứ hai, `tail` vẫn trỏ tới node ZM004 đã bị gỡ khỏi chuỗi. `add_last("ZM005")` gắn ZM005 vào `tail.next`, tức là gắn vào node đã bị gỡ chứ không phải node cuối thật (ZM002). Duyệt từ `head` không bao giờ đi tới node ZM004 cũ đó nên không thấy ZM005, dù `size` vẫn tăng.

## 6. AttributeError trên danh sách rỗng

Danh sách rỗng có `head = None`. Câu lệnh `prev = playlist.head` làm `prev = None`, rồi điều kiện `prev.next` truy cập thuộc tính `next` của `None` nên báo `AttributeError: 'NoneType' object has no attribute 'next'`.

## 7. Các trường hợp cần kiểm tra trước khi gỡ node (theo thứ tự)

| Thứ tự | Trường hợp | Xử lý | Trả về |
|---|---|---|---|
| 1 | Danh sách rỗng (`head is None`) | Không làm gì | False |
| 2 | Bài đã ở đầu (`head.value == code`) | Không làm gì | True |
| 3 | Duyệt tìm, không thấy bài | Không thay đổi danh sách | False |
| 4 | Bài ở cuối (`node == tail`) | Gỡ node, `tail = prev`, đưa lên đầu | True |
| 5 | Bài ở giữa | Gỡ node, đưa lên đầu | True |

Phải kiểm tra rỗng trước (để không truy cập `head.value` trên `None`), kiểm tra head trước khi duyệt (vì vòng duyệt chỉ xét `prev.next`).

## 8. Big-O thời gian

Thời gian là **O(n)** với n là số bài. Vòng `while` tìm bài trước vị trí cần gỡ phải duyệt tuyến tính trong trường hợp xấu nhất (bài ở cuối hoặc không có). Các bước còn lại (gỡ node, cập nhật `tail`, đưa lên đầu) chỉ gồm vài phép gán con trỏ nên đều O(1).
