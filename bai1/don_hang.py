"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục GHTK.

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn hàng."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    order_count = len(orders)
    total = 0

    for order in orders:
        total += order[3]

    return order_count, total


def find_order(orders, code):
    """Tìm đơn theo mã, không phân biệt hoa thường và bỏ khoảng trắng hai đầu.
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã).
    """
    search_code = code.strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1
        if order[0].upper() == search_code:
            return order, comparisons

    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới.

    Dữ liệu sai báo ValueError với thông báo được quy định; danh sách giữ nguyên.
    """
    new_code = code.strip().upper()
    new_name = name.strip()
    new_district = district.strip()
    money_text = cod_text.strip()

    if not new_code:
        raise ValueError("Mã đơn không được để trống")

    # Kiểm tra trùng mã không phân biệt chữ hoa, chữ thường.
    for order in orders:
        if order[0].upper() == new_code:
            raise ValueError(f"Mã đơn {new_code} đã tồn tại")

    if not new_name:
        raise ValueError("Người nhận không được để trống")

    if not new_district:
        raise ValueError("Quận không được để trống")

    # Chỉ nhận chuỗi biểu diễn số nguyên không âm.
    if not money_text.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    cod = int(money_text)
    new_order = [new_code, new_name, new_district, cod]
    orders.append(new_order)

    return new_order


def count_by_district(orders, district):
    """Đếm số đơn của một quận, không phân biệt hoa thường."""
    search_district = district.strip().casefold()
    count = 0

    for order in orders:
        if order[2].strip().casefold() == search_district:
            count += 1

    return count
