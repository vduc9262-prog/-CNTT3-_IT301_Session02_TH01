"""Giao diện dòng lệnh GHTK Daily Orders CLI."""

from don_hang import (add_order,count_by_district,find_order,format_order,make_orders,money,total_cod,)


def show_menu():
    """In menu chính."""
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    """In từng đơn và tổng số đơn, tổng tiền thu hộ."""
    for index, order in enumerate(orders, start=1):
        print(f"{index}. {format_order(order)}")

    order_count, total = total_cod(orders)
    print(f"Tổng: {order_count} đơn, thu hộ {money(total)}")


def main():
    """Chạy menu cho đến khi người dùng chọn thoát."""
    orders = make_orders()

    while True:
        show_menu()

        try:
            choice_text = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            # Kết thúc an toàn nếu đầu vào đã đóng.
            break

        if choice_text not in ("1", "2", "3", "4", "5"):
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice_text == "1":
            show_orders(orders)

        elif choice_text == "2":
            try:
                code = input("Nhập mã đơn: ")
                name = input("Nhập người nhận: ")
                district = input("Nhập quận: ")
                cod_text = input("Nhập tiền thu hộ: ")

                new_order = add_order(orders, code, name, district, cod_text)
                print(f"Đã thêm đơn {new_order[0]}. Hiện có {len(orders)} đơn.")
            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Dữ liệu nhập không đầy đủ")

        elif choice_text == "3":
            code = input("Nhập mã đơn: ")
            order, comparisons = find_order(orders, code)

            if order is not None:
                print(
                    f"Tìm thấy: {format_order(order)} "
                    f"(đã so sánh {comparisons} mã)."
                )
            else:
                print(
                    f"Không tìm thấy đơn {code.strip().upper()} "
                    f"(đã so sánh {comparisons} mã)."
                )

        elif choice_text == "4":
            district = input("Nhập tên quận: ")
            count = count_by_district(orders, district)
            print(f"Quận {district.strip()} có {count} đơn.")

        elif choice_text == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
