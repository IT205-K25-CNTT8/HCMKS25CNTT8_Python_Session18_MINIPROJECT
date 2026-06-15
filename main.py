orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]


def show_orders(order_list):
    if not order_list:
        print("Hệ thống hiện chưa có đơn hàng nào!")
        return

    print("— DANH SÁCH ĐƠN HÀNG ĐẠI LÝ —")
    print(f"{'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<25} | {'GIÁ TRỊ (VND)':>15} | {'TRẠNG THÁI':<10}")

    for order in order_list:
        print(f"{order['id']:<10} | {order['name']:<25} | {order['price']:>15,} | {order['status']:<10}")


def add_order(order_list):
    order_id = input("Nhập mã đơn hàng: ").strip()
    if not order_id:
        print("[Lỗi]: Mã đơn hàng không được để trống!")
        return

    for order in order_list:
        if order['id'] == order_id:
            print(f"[Lỗi ERR-01]: Mã đơn hàng {order_id} đã tồn tại!")
            return

    name = input("Nhập tên đại lý: ").strip()
    if not name:
        print("[Lỗi]: Tên đại lý không được để trống!")
        return

    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng (VND): "))
            if price <= 0:
                print("[Lỗi]: Giá trị phải lớn hơn 0!")
                continue
            break
        except ValueError:
            print("[Lỗi]: Giá trị phải là số nguyên!")

    order_list.append({'id': order_id, 'name': name, 'price': price, 'status': 'Unpaid'})
    print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")


def update_status(order_list):
    order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip()

    for order in order_list:
        if order['id'] == order_id:
            if order['status'] == 'Paid':
                print(f"[Lỗi ERR-04]: Đơn hàng {order_id} đã được thanh toán trước đó!")
                return

            order['status'] = 'Paid'
            print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật sang trạng thái Paid!")
            return

    print(f"[Lỗi ERR-03]: Không tìm thấy đơn hàng nào có mã {order_id}!")


def calculate_revenue(order_list):
    total = sum(order['price'] for order in order_list if order['status'] == 'Paid')
    discount_rate = 0.05 if total >= 100_000_000 else 0
    discount_amount = total * discount_rate
    return total, discount_rate, discount_amount


def main():
    while True:
        print("\n— MENU HỆ THỐNG —")
        print("1. Xem danh sách đơn hàng")
        print("2. Tạo mới đơn hàng")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Báo cáo tài chính doanh nghiệp")
        print("5. Thoát chương trình")

        try:
            choice = int(input("Mời chọn chức năng (1-5): "))
        except ValueError:
            print("[Lỗi]: Vui lòng nhập số từ 1 đến 5!")
            continue

        if choice == 1:
            show_orders(orders)

        elif choice == 2:
            add_order(orders)

        elif choice == 3:
            update_status(orders)

        elif choice == 4:
            total, rate, discount = calculate_revenue(orders)
            print("— BÁO CÁO TÀI CHÍNH DOANH NGHIỆP —")
            print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {total:,} VND")
            print(f"+ Tỷ lệ chiết khấu áp dụng: {int(rate*100)}%")
            print(f"+ Số tiền chiết khấu đại lý nhận lại: {int(discount):,} VND")

        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng phần mềm!")
            print("[Chương trình kết thúc]")
            break

        else:
            print("[Lỗi]: Lựa chọn không hợp lệ!")
