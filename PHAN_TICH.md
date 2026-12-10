# Phân tích và thiết kế: kiểm tra thẻ định dạng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `check_tags` | text là chuỗi mô tả | None nếu các thẻ đều mở, đóng đúng cặp và đúng thứ tự | Trả về dòng lỗi đầu tiên: thẻ đóng không khớp, thẻ đóng không có thẻ mở, hoặc thẻ mở chưa đóng |
| `review_message` | text là chuỗi mô tả | Chuỗi “Hợp lệ (n thẻ).”, tính cả thẻ tự đóng | Chuỗi bắt đầu bằng “Từ chối: ” và theo sau là dòng lỗi từ check_tags |

## 2. Ngăn xếp lưu gì; chạy tay

Mỗi phần tử trong ngăn xếp lưu tên thẻ viết thường, cách viết mở của thẻ và vị trí mở. Nhờ đó có thể so tên khi gặp thẻ đóng và in được tên thẻ cùng vị trí khi báo lỗi.

Với mô tả &lt;b&gt;Giảm &lt;i&gt;50%&lt;/b&gt;&lt;/i&gt;, các thẻ được xử lý theo thứ tự dưới đây. Tại thẻ đóng không khớp, chương trình trả lỗi ngay nên không xử lý các thẻ phía sau.

| Thẻ (vị trí) | Ngăn xếp sau thẻ |
|---|---|
| &lt;b&gt; (0) | b ở vị trí 0 |
| &lt;i&gt; (8) | b ở vị trí 0; i ở vị trí 8 |
| &lt;/b&gt; (14) | lỗi vì đỉnh ngăn xếp là i ở vị trí 8; thông báo thẻ đóng không khớp |

## 3. Ba kiểu sai và ba thông báo

Thẻ đóng không khớp với thẻ mở trên cùng thì báo “không khớp”, đồng thời nêu vị trí của cả hai thẻ. Thẻ đóng gặp khi ngăn xếp rỗng thì báo “không có thẻ mở”. Hết mô tả mà ngăn xếp còn thẻ mở thì báo “chưa đóng”.

Các lỗi tương tự kiểm tra dấu ngoặc: đóng sai loại tương ứng dấu ngoặc không khớp; đóng khi không có dấu mở tương ứng đóng thừa; còn dấu mở trong ngăn xếp khi hết chuỗi tương ứng thiếu dấu đóng.

## 4. Thẻ chưa đóng: báo thẻ nào

Thẻ mở sau cùng nằm trên đỉnh ngăn xếp. Do quy tắc lồng thẻ, phải đóng thẻ trong cùng trước khi đóng các thẻ bên ngoài. Vì vậy nếu hết mô tả mà còn nhiều thẻ mở, thẻ trên đỉnh là thẻ gần nhất đáng lẽ phải được đóng và là thẻ cần báo trước.

Nếu chỉ đếm riêng số lần mở và đóng mỗi tên thẻ, mô tả `<b><i></b></i>` sẽ bị nhận nhầm là hợp lệ: cả b và i đều có một thẻ mở và một thẻ đóng, nhưng thứ tự lồng sai. Ngăn xếp phát hiện `</b>` không khớp với thẻ i đang nằm trên cùng.

Nếu cho phép thuộc tính như `<a href=...>`, phần tách thẻ phải đổi để lấy đúng tên thẻ trước thuộc tính và nhận diện dấu `>` trong cú pháp mới. Phần ngăn xếp vẫn lưu tên thẻ cùng vị trí mở, rồi so tên đó với thẻ đóng như hiện tại.

## 5. Bộ dữ liệu thử

| Mô tả | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| &lt;b&gt;Tai nghe&lt;/b&gt;&lt;br/&gt; | Hợp lệ, 3 thẻ khi dùng review_message | Hợp lệ (3 thẻ). |
| &lt;b&gt;Giảm &lt;i&gt;50%&lt;/b&gt;&lt;/i&gt; | Thẻ đóng b ở vị trí 14 không khớp với thẻ mở i ở vị trí 8 | Từ chối: Thẻ &lt;/b&gt; ở vị trí 14 không khớp với &lt;i&gt; ở vị trí 8 |
| Giá &lt; 100k, &lt;/u&gt;bảo hành | Dấu nhỏ hơn không phải thẻ; thẻ đóng u ở vị trí 12 không có thẻ mở | Thẻ &lt;/u&gt; ở vị trí 12 không có thẻ mở |
| &lt;ul&gt;&lt;li&gt;Màu đen&lt;li&gt;Màu trắng&lt;/ul&gt; | Thẻ đóng ul ở vị trí 28 không khớp với thẻ mở li ở vị trí 15 | Thẻ &lt;/ul&gt; ở vị trí 28 không khớp với &lt;li&gt; ở vị trí 15 |
| &lt;b&gt;Hàng &lt;i&gt;mới | Thẻ i ở vị trí 8 chưa đóng | Thẻ &lt;i&gt; ở vị trí 8 chưa đóng |
| &lt;B&gt;Hàng chính hãng&lt;/b&gt;&lt;br/&gt; | Hợp lệ, không phân biệt hoa thường; tổng cộng 3 thẻ | Hợp lệ (3 thẻ). |
| 20.000 thẻ b mở lồng nhau, rồi nội dung và 20.000 thẻ b đóng | Hợp lệ, xử lý bằng ngăn xếp không đệ quy | None; kiểm thử độ sâu 20.000 đã chạy đạt |

## 6. Độ phức tạp

Gọi n là độ dài mô tả và t là số thẻ được tìm thấy. Duyệt các thẻ và thao tác push, pop trên ngăn xếp tốn O(t) thời gian. Ngăn xếp và danh sách thẻ do hàm find_tags trả về cần O(t) bộ nhớ phụ.

Hàm find_tags có sẵn tìm dấu > từ mỗi dấu <. Với mô tả bình thường, việc quét mất O(n), nên tổng thời gian là O(n + t), thường viết gọn là O(n). Ở trường hợp xấu có rất nhiều dấu < không có dấu >, mỗi lần tìm có thể quét lại phần còn lại; theo đúng hàm có sẵn, thời gian xấu nhất là O(n²). Phần kiểm tra ngăn xếp vẫn chỉ là O(t).
