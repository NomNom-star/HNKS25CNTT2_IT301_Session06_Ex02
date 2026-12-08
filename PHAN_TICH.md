# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Input | Output khi thành công | Trường hợp lỗi / bẫy |
|---|---|---|---|
| Tạo phòng `make_hall` | Số hàng `rows`, số ghế mỗi hàng `cols` (số nguyên) | Ma trận `rows × cols`, mọi ô là `"."`; mỗi hàng là list riêng | Nếu `rows` không phải số nguyên từ 1–26 hoặc `cols` không phải số nguyên từ 1–30: `ValueError("Kích thước phòng không hợp lệ")` |
| Xem sơ đồ | Không có | In sơ đồ bằng `render`; in `Còn trống <a>/<n> ghế` | Không có |
| Đọc tên ghế `parse_seat` | Chuỗi tên ghế, ví dụ `C5` | Bộ `(2, 4)` với `C5` trong phòng 5 × 10 | `5B`, `CC5`, chuỗi rỗng, ký tự không phải số: `Ghế không hợp lệ`; hàng/ghế vượt kích thước, ví dụ `F1`, `A11`, `A0`: `Ghế ngoài phòng chiếu` |
| Đặt ghế `book` | Phòng và tên ghế | Đổi `"."` thành `"X"`, trả tên ghế chuẩn; CLI in `Đã đặt ghế C5.` | Tên ghế sai như trên; ghế đã đặt: `Ghế <ghế> đã có người đặt` |
| Hủy ghế `cancel` | Phòng và tên ghế | Đổi `"X"` thành `"."`, trả tên ghế chuẩn; CLI in `Đã hủy ghế C5.` | Tên ghế sai như trên; ghế trống: `Ghế <ghế> chưa được đặt` |
| Đếm ghế trống `free_count` | Phòng | Bộ `(số ghế trống, tổng số ghế)`; phòng mẫu là `(44, 50)` | Không có |
| Tìm khối `find_block` | Phòng và số người `k` | Cặp tên ghế đầu/cuối của khối trống đầu tiên; nếu không có trả `None` | `k` không phải số nguyên từ 1–10: `Số người phải là số nguyên từ 1 đến 10` |
| Menu | Lựa chọn 1–5 | Thực hiện chức năng; chọn 5 in lời chào và thoát | Mọi lựa chọn khác, kể cả chữ hoặc Enter: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Với `parse_seat`, chương trình bỏ khoảng trắng đầu/cuối và chuyển chữ hàng thành chữ hoa. Tên hợp lệ có đúng một chữ cái hàng theo sau bởi một số nguyên dương. Sau khi kiểm tra dạng, chương trình mới kiểm tra ghế có nằm trong phòng hay không.

## 2. Luồng chương trình

1. Tạo phòng mẫu 5 hàng × 10 ghế; lần lượt đặt `A3`, `A4`, `C5`, `C6`, `C7`, `E1`.
2. Hiện menu và đọc lựa chọn.
3. Nếu chọn 1: gọi `render`, gọi `free_count`, in sơ đồ và số ghế còn trống.
4. Nếu chọn 2: đọc tên ghế, gọi `book`; nếu có `ValueError` thì in `Lỗi: <thông báo>`.
5. Nếu chọn 3: đọc tên ghế, gọi `cancel`; nếu có `ValueError` thì in `Lỗi: <thông báo>`.
6. Nếu chọn 4: đọc số người, chuyển thành số nguyên và gọi `find_block`. Nếu có khối thì in gợi ý; nếu kết quả là `None` thì in `Không còn đủ ghế liền nhau.`. Nếu dữ liệu không hợp lệ thì in thông báo số người.
7. Nếu chọn 5: in `Chúc quý khách xem phim vui vẻ!` và kết thúc vòng lặp.
8. Nếu lựa chọn khác: in thông báo menu không hợp lệ rồi quay lại menu. Lỗi của một thao tác không làm dừng chương trình.

Các hàm nghiệp vụ trong `ghe_cgv.py` chỉ xử lý dữ liệu và trả kết quả hoặc phát sinh `ValueError`; không gọi `input()` hay `print()`.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng `is`

### Cách tạo sai: các hàng cùng tham chiếu một list

```python
hall = [["."] * 3] * 2
```

Sơ đồ tham chiếu:

```text
hall ──┬──> hàng 0 ──┐
       └──> hàng 1 ──┴──> ["." , "." , "."]
```

Kiểm chứng:

```python
hall = [["."] * 3] * 2
print(hall[0] is hall[1])  # True
hall[0][1] = "X"
print(hall)               # [['.', 'X', '.'], ['.', 'X', '.']]
```

Hai phần tử hàng trỏ đến cùng một list nên sửa một hàng làm hàng còn lại thay đổi.

### Cách tạo đúng: tạo list mới cho từng hàng

```python
hall = [["."] * 3 for _ in range(2)]
```

Sơ đồ tham chiếu:

```text
hall ──┬──> hàng 0 ──> [".", ".", "."]
       └──> hàng 1 ──> [".", ".", "."]
```

Kiểm chứng:

```python
hall = [["."] * 3 for _ in range(2)]
print(hall[0] is hall[1])  # False
hall[0][1] = "X"
print(hall)               # [['.', 'X', '.'], ['.', '.', '.']]
```

Mỗi lần lặp tạo một list hàng mới, do đó các hàng độc lập.

## 4. Công thức chỉ số và Big-O

Với tên ghế `C5`:
- Chỉ số hàng: `ord("C") - ord("A") = 2`.
- Chỉ số ghế: `int("5") - 1 = 4`.
- Vì Python đánh chỉ số từ 0 nên truy cập bằng `hall[2][4]`.

| Thao tác | Big-O theo R, C | Lý do |
|---|---:|---|
| Đặt ghế / hủy ghế | `O(1)` | Phân tích tên ghế và truy cập, cập nhật một ô theo chỉ số đều là thời gian hằng số. |
| Đếm ghế trống | `O(R × C)` | Duyệt tất cả `R` hàng và tối đa `C` ghế mỗi hàng. |
| Tìm khối ghế | `O(R × C)` | Mỗi hàng chỉ duyệt một lượt; tổng số ô được xét tối đa là `R × C`. |

Tạo phòng cần `O(R × C)` thời gian và bộ nhớ để tạo toàn bộ ô ghế.
