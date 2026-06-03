# Danh sách sản phẩm ban đầu
product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7}
]

def show_menu():
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

def get_product(p_id):
    for p in product_list:
        if p["product_id"] == p_id:
            return p
    return None

while True:
    show_menu()
    choice = input("Nhập lựa chọn của bạn: ")

    if choice == '1':
        print("\nDanh sách sản phẩm hiện tại:")
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            for i, p in enumerate(product_list, 1):
                if p['quantity'] == 0: status = "Hết hàng"
                elif p['quantity'] <= 5: status = "Sắp hết hàng"
                else: status = "Còn hàng"
                print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")

    elif choice == '2':
        p_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        p = get_product(p_id)
        if not p:
            print("Không tìm thấy sản phẩm cần bán")
        else:
            try:
                qty = int(input("Nhập số lượng khách mua: "))
                if qty <= 0: print("Số lượng mua không hợp lệ")
                elif qty > p['quantity']: print("Số lượng trong kho không đủ để bán")
                else:
                    p['quantity'] -= qty
                    p['sold'] += qty
                    print(f"Thanh toán thành công: {qty * p['price']} VND")
            except ValueError:
                print("Số lượng mua không hợp lệ")

    elif choice == '3':
        p_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        p = get_product(p_id)
        if not p:
            print("Không tìm thấy sản phẩm cần nhập kho")
        else:
            try:
                qty = int(input("Nhập số lượng nhập thêm: "))
                if qty <= 0: print("Số lượng nhập kho không hợp lệ")
                else:
                    p['quantity'] += qty
                    print("Nhập hàng thành công!")
            except ValueError:
                print("Số lượng nhập kho không hợp lệ")

    elif choice == '4':
        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
        total_revenue = 0
        max_sold = -1
        best_seller = ""
        has_sold = False

        for p in product_list:
            if p['sold'] > 0:
                has_sold = True
                revenue = p['price'] * p['sold']
                total_revenue += revenue
                print(f"- {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {revenue}")
                if p['sold'] > max_sold:
                    max_sold = p['sold']
                    best_seller = p['product_name']
        
        if not has_sold:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller}")

    elif choice == '5':
        print("Thoát chương trình.")
        break
    else:
        print("\"Lựa chọn không hợp lệ\", vui lòng nhập lại!")