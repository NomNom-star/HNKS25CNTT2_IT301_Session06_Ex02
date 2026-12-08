"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt).
Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Tạo phòng trống; mỗi hàng là một list riêng."""
    if (type(rows) is not int or type(cols) is not int
            or not 1 <= rows <= 26 or not 1 <= cols <= 30):
        raise ValueError("Kích thước phòng không hợp lệ")

    return [["."] * cols for _ in range(rows)]


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ và dòng màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi tên ghế thành (chỉ số hàng, chỉ số ghế), đều tính từ 0."""
    if not isinstance(text, str):
        raise ValueError("Ghế không hợp lệ")

    seat_name = text.strip().upper()
    if len(seat_name) < 2 or not ("A" <= seat_name[0] <= "Z"):
        raise ValueError("Ghế không hợp lệ")

    number_text = seat_name[1:]
    if not number_text.isascii() or not number_text.isdigit():
        raise ValueError("Ghế không hợp lệ")

    row_index = ord(seat_name[0]) - ord("A")
    col_number = int(number_text)

    if (row_index >= len(hall) or col_number < 1
            or col_number > len(hall[0])):
        raise ValueError("Ghế ngoài phòng chiếu")

    return row_index, col_number - 1


def book(hall, text):
    """Đặt một ghế trống và trả về tên ghế chuẩn."""
    row_index, col_index = parse_seat(hall, text)
    seat_name = chr(65 + row_index) + str(col_index + 1)

    if hall[row_index][col_index] == "X":
        raise ValueError(f"Ghế {seat_name} đã có người đặt")

    hall[row_index][col_index] = "X"
    return seat_name


def cancel(hall, text):
    """Hủy một ghế đã đặt và trả về tên ghế chuẩn."""
    row_index, col_index = parse_seat(hall, text)
    seat_name = chr(65 + row_index) + str(col_index + 1)

    if hall[row_index][col_index] == ".":
        raise ValueError(f"Ghế {seat_name} chưa được đặt")

    hall[row_index][col_index] = "."
    return seat_name


def free_count(hall):
    """Trả về số ghế trống và tổng số ghế."""
    total = 0
    available = 0

    for row in hall:
        total += len(row)
        for seat in row:
            if seat == ".":
                available += 1

    return available, total


def find_block(hall, k):
    """Tìm khối k ghế trống đầu tiên, duyệt mỗi hàng đúng một lượt."""
    if type(k) is not int or k < 1:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")

    for row_index, row in enumerate(hall):
        count = 0
        start_index = 0

        for col_index, seat in enumerate(row):
            if seat == ".":
                if count == 0:
                    start_index = col_index
                count += 1

                if count == k:
                    row_name = chr(65 + row_index)
                    first_seat = row_name + str(start_index + 1)
                    last_seat = row_name + str(col_index + 1)
                    return first_seat, last_seat
            else:
                count = 0

    return None
