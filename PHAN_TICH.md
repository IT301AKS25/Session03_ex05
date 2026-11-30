# PHÂN TÍCH VÀ THIẾT KẾ: VIETTEL TOWER ACCESS LOG CLI

## 1 Input / Output

| Chức năng         | Input                   | Output                            | Trường hợp lỗi                                        |
| ----------------- | ----------------------- | --------------------------------- | ----------------------------------------------------- |
| Xem lượt gần nhất | k: int                  | k lượt mới nhất, đảo ngược thứ tự | k không phải số nguyên dương: báo lỗi                 |
| Ghi lượt mới      | Mã thẻ, giờ HH:MM       | Thêm lượt vào cuối nhật ký        | Sai mã thẻ, sai giờ hoặc giờ lùi: báo lỗi             |
| Đếm lượt thẻ      | Mã thẻ                  | Số lượt quẹt của thẻ              | Không có thẻ: trả về 0                                |
| Giờ đông nhất     | Nhật ký                 | Giờ có nhiều lượt nhất            | Bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0) |
| Đo hiệu năng      | n = 20000, 40000, 80000 | Bảng thời gian và tỉ lệ tăng      | Không có                                              |
| Thoát             | Lựa chọn 5              | Thông báo thoát                   | Không có                                              |

### Các trường hợp kiểm tra dữ liệu

- Giờ sai: báo "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
- Giờ nhỏ hơn lượt cuối: báo "Giờ quẹt không được sớm hơn lượt trước (HH:MM)"
- Mã thẻ sai: báo "Mã thẻ phải gồm VT và 4 chữ số"
- k sai: báo "Số lượt phải là số nguyên dương"
- Menu phụ sai: "Lựa chọn không hợp lệ"
- Menu chính sai: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5"

## 2 Luồng chương trình

1 Khởi tạo nhật ký bằng make_logs()
2 Hiển thị menu chính
3 Nhập lựa chọn từ 1 đến 5
4 Thực hiện chức năng tương ứng:

- 1: Nhập k, lấy và in các lượt gần nhất
- 2: Nhập mã thẻ và giờ, kiểm tra rồi thêm lượt
- 3: Hiển thị menu phụ, thực hiện tra cứu
- 4: Đo thời gian bằng benchmark và in bảng
- 5: In thông báo và kết thúc chương trình
  5 Nếu nhập sai, thông báo lỗi và quay lại menu

## 3 Độ phức tạp thuật toán

Gọi n là số lượt trong nhật ký, k là số lượt cần xem

| Thao tác            | Big-O thời gian  | Bộ nhớ phụ   |
| ------------------- | ---------------- | ------------ |
| Xem k lượt gần nhất | O(k)             | O(k)         |
| Ghi lượt mới        | O(1) trung bình  | O(1)         |
| Đếm lượt theo thẻ   | O(n)             | O(1)         |
| Tìm giờ đông nhất   | O(n + 24) = O(n) | O(24) = O(1) |

Giải thích:

- Xem lượt gần nhất chỉ lấy k phần tử cuối và đảo thứ tự
- Ghi lượt mới thêm một phần tử vào cuối danh sách
- Đếm thẻ phải duyệt toàn bộ nhật ký
- Tìm giờ đông nhất duyệt nhật ký một lần và sử dụng 24 bộ đếm cố định

## 4 Đo hiệu năng

Phiên bản Python: Ghi phiên bản Python thực tế đang sử dụng

| n     | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
| ----- | --------------------: | -----------------: |
| 20000 |             Ghi số đo |          Ghi số đo |
| 40000 |             Ghi số đo |          Ghi số đo |
| 80000 |             Ghi số đo |          Ghi số đo |

Nhận xét:

Khi số lượt nhật ký tăng gấp đôi, thời gian thực hiện hai thao tác
thường tăng khoảng 2 lần vì cả hai đều có độ phức tạp O(n)

Kết quả thực tế có thể chênh lệch do CPU, bộ nhớ, hệ điều hành,
tải máy và sai số đo thời gian

Không nên kết luận từ một lần chạy vì kết quả có thể bị ảnh hưởng
bởi các tác động ngẫu nhiên Cần đo nhiều lần và lấy kết quả trung bình
để đánh giá chính xác hơn
