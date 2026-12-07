# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng                                    | Dữ liệu nhập (kiểu)       | Kết quả in ra khi hợp lệ                                         | Thông báo trong các bẫy                                                                                                                                                                                    |
| ---------------------------------------------- | ----------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1 xem danh sách đơn và tổng tiền thu hộ | number                        | danh sách dữ liệu có sẵn                                        | nhập chữ khiến chương trình ko triển khai đc chức năng                                                                                                                                               |
| 2 thêm đơn mới                             | str                           | thêm vào cuối danh sách và in đã thêm                        | dữ liệu thêm đơn sai                                                                                                                                                                                      |
| 3 tra cứu theo đơn mã                      | str                           | in đơn tìm thấy hoặc ko tìm thấy , kèm số lần so sánh mã | mã tra cứu gõ ko chuẩn hoặc ko có                                                                                                                                                                        |
| 4 đếm đơn theo quận                       | str                           | in tên quận có (k) đơn                                          | nếu quận ko tồn tại trong danh sách in quận tên có 0 đơn.                                                                                                                                            |
| Menu                                           | lựa chọn chức năng: 12345 | nếu chọn 5: in tạm biệt và kết thúc chương trình           | ** Lựa chọn menu không hợp lệ.** `abc`, `7`, `2.5`, bấm Enter không nhập gì: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại, chương trình không dừng. |

## 2. Luồng chương trình



**Bước 1:** Bắt đầu chương trình, gọi `<span>make_orders()</span>` để tạo danh sách đơn hàng ban đầu. Danh sách này là bản sao của `<span>SAMPLE_ORDERS</span>`.

**Bước 2:** Hiển thị menu chính và yêu cầu người dùng nhập lựa chọn từ 1 đến 5.

**Bước 3:** Kiểm tra lựa chọn:

* Nếu không thuộc 1, 2, 3, 4, 5: in thông báo lựa chọn không hợp lệ và quay lại menu.
* Nếu hợp lệ: thực hiện chức năng tương ứng.

**Bước 4:** Xử lý từng chức năng:

* **Chọn 1:** Duyệt danh sách đơn, in từng đơn kèm số thứ tự, tính tổng số đơn và tổng tiền thu hộ rồi in kết quả.
* **Chọn 2:** Nhập mã đơn, người nhận, quận và tiền thu hộ. Gọi `<span>add_order()</span>` để kiểm tra dữ liệu. Nếu hợp lệ thì thêm đơn vào cuối danh sách và thông báo thành công. Nếu có `<span>ValueError</span>`, in `<span>Lỗi: <thông báo></span>` và giữ nguyên danh sách.
* **Chọn 3:** Nhập mã đơn cần tìm. Gọi `<span>find_order()</span>` để tìm kiếm từ đầu danh sách. Nếu tìm thấy thì in thông tin đơn; nếu không tìm thấy thì in thông báo tương ứng. Cả hai trường hợp đều hiển thị số lần so sánh mã.
* **Chọn 4:** Nhập tên quận. Gọi `<span>count_by_district()</span>` để đếm số đơn thuộc quận đó và in kết quả.
* **Chọn 5:** In `<span>Đã lưu ca làm việc. Tạm biệt!</span>` và kết thúc vòng lặp menu.

**Bước 5:** Chương trình tiếp tục hiển thị menu sau khi hoàn thành các chức năng từ 1 đến 4 cho đến khi người dùng chọn 5.

## 3. Số lần so sánh của tra cứu

| Trường hợp  | 5 đơn mẫu | n đơn  |
| -------------- | ------------ | -------- |
| Mã ở đầu   | 1 lần       | 1 lần   |
| Mã ở cuối   | 1 lần       | n lần   |
| Mã không có | 5 lần       | n lần  |

## 4. Big-O

Chức năng

Big-O thời gian

Lý do

1. Xem danh sách và tổng tiền thu hộ

O(n)

Phải duyệt qua toàn bộ n đơn để in thông tin và tính tổng tiền thu hộ.

2. Thêm đơn mới

O(n)

Phải kiểm tra mã đơn đã tồn tại hay chưa bằng cách duyệt danh sách. Thao tác thêm vào cuối list có độ phức tạp trung bình O(1).

3. Tra cứu đơn theo mã

O(n)

Sử dụng tìm kiếm tuyến tính, trong trường hợp xấu nhất phải so sánh toàn bộ n mã đơn.

4. Đếm đơn theo quận

O(n)

Phải duyệt toàn bộ danh sách để kiểm tra và đếm các đơn thuộc quận cần tìm.

5. Thoát chương trình

O(1)

Chỉ thực hiện thao tác kết thúc vòng lặp, không cần duyệt danh sách.
