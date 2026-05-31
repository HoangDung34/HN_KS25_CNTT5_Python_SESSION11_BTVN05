product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    try:
            choice = int(input("""
            ===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====
            1. Hiển thị danh sách sản phẩm
            2. Bán sản phẩm cho khách hàng
            3. Xử lý đổi trả sản phẩm
            4. Áp dụng giảm giá cho sản phẩm
            5. Nhập thêm hàng vào kho cửa hàng
            6. Thoát chương trình
            Nhập lựa chọn: 
            """))
    except:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")

                for index, product in enumerate(product_list, start=1):

                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(f"{index}. Mã SP: {product['product_id']} | " f"Tên: {product['product_name']} | " f"Giá: {product['price']} | " f"Tồn kho: {product['quantity']} | " f"Đã bán: {product['sold']} | " f"Đổi trả: {product['returned']} | " f"Giảm giá: {product['discount']}% | " f"Trạng thái: {status}")
        case 2:
            product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    quantity_buy = int(input("Nhập số lượng khách mua: "))

                    if quantity_buy <= 0:
                        print("Số lượng mua không hợp lệ")
                    elif quantity_buy > product["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                    else:
                        final_price = (product["price"] * (100 - product["discount"]) / 100)

                        total_money = final_price * quantity_buy

                        product["quantity"] -= quantity_buy
                        product["sold"] += quantity_buy

                        print("Bán hàng thành công")
                        print(f"Tổng tiền khách cần thanh toán: {int(total_money)}")
                    break

            if found == False:
                print("Không tìm thấy sản phẩm cần bán")

        case 3:
            product_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    quantity_return = int(input("Nhập số lượng đổi/trả: "))
                   
                    if quantity_return <= 0:
                        print("Số lượng đổi/trả không hợp lệ")
                    elif quantity_return > product["sold"]:
                        print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                    else:
                        refund_price = (product["price"] * (100 - product["discount"]) / 100)

                        refund_money = (refund_price * quantity_return)

                        product["sold"] -= quantity_return
                        product["quantity"] += quantity_return
                        product["returned"] += quantity_return

                        print("Đổi trả thành công")
                        print(f"Số tiền hoàn lại: {int(refund_money)}")

                    break
            if found == False:
                print("Không tìm thấy sản phẩm cần đổi trả")
        case 4:
            product_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    discount = int(input("Nhập phần trăm giảm giá: "))

                    if discount < 0 or discount > 70:
                        print("Phần trăm giảm giá không hợp lệ")
                    else:
                        product["discount"] = discount
                        print("Áp dụng giảm giá thành công")

                    break

            if found == False:
                print("Không tìm thấy sản phẩm")
        case 5:
            product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

            found = False

            for product in product_list:
                if product["product_id"] == product_id:
                    found = True

                    quantity_import = int(input("Nhập số lượng nhập thêm: "))
                    
                    if quantity_import <= 0:
                        print("Số lượng nhập kho không hợp lệ")
                    else:
                        product["quantity"] += quantity_import
                        print("Nhập thêm hàng thành công")

                    break
            if found == False:
                print("Không tìm thấy sản phẩm cần nhập kho")
        case 6:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")