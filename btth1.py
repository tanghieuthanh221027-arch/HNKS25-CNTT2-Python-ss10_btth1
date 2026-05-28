cart_items = [
    ["P001", "Điện thoại iPhone 15", 1, 25000000],
    ["P002", "Ốp lưng Silicon", 2, 150000]
]

while True :

    choice = input('''
SHOPEE CART MANAGEMENT SYSTEM
1 Xem chi tiết giỏ hàng & Tính tổng tiền
2 Thêm sản phẩm mới / Cộng dồn số lượng
3 Cập nhật số lượng của một sản phẩm
4 Xóa sản phẩm khỏi giỏ hàng
5 Thoát chương trình
Mời bạn chọn chức năng (1-5): ''')

    if not choice.isdigit() :
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    if choice < 1 or choice > 5 :
        print("Lựa chọn không hợp lệ")
        continue

    if choice == 1 :
        if len(cart_items) == 0 :
            print("Giỏ hàng đang trống")
            continue
        total_quantity = 0
        total_price = 0
        print("\n===== CHI TIẾT GIỎ HÀNG =====\n")
        print(f"{'STT':<5}{'Mã SP':<10}{'Tên Sản Phẩm':<30}{'SL':<8}{'Đơn Giá':<18}{'Thành Tiền'}")
        print("-" * 90)

        for index in range(len(cart_items)) :
            product_id = cart_items[index][0]
            product_name = cart_items[index][1]
            quantity = cart_items[index][2]
            price = cart_items[index][3]

            subtotal = quantity * price
            total_quantity += quantity
            total_price += subtotal
            print(f"{index + 1:<5}{product_id:<10}{product_name:<30}{quantity:<8}{f'{price:,}đ':<18}{subtotal:,}đ")
        print("-" * 90)
        print(f" Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
        print(f" Tổng tiền thanh toán : {total_price:,}đ")

    elif choice == 2 :
        product_id = input("Nhập mã sản phẩm : ")
        product_name = input("Nhập tên sản phẩm : ")
        quantity = input("Nhập số lượng : ")
        price = input("Nhập đơn giá : ")

        if not quantity.isdigit() or not price.isdigit() :
            print("Số lượng hoặc đơn giá không hợp lệ")
            continue

        quantity = int(quantity)
        price = int(price)

        if quantity <= 0 or price <= 0 :
            print("Số lượng và đơn giá phải lớn hơn 0")
            continue

        for item in cart_items :
            if item[0] == product_id :
                item[2] += quantity
                print("Đã cộng dồn số lượng sản phẩm")
                break

        else :
            cart_items.append([product_id,product_name,quantity,price])
            print("Đã thêm sản phẩm mới")

    elif choice == 3 :
        product_id = input("Nhập mã sản phẩm cần cập nhật : ")
        new_quantity = input("Nhập số lượng mới : ")

        if not new_quantity.isdigit() :
            print("Số lượng không hợp lệ")
            continue

        new_quantity = int(new_quantity)

        if new_quantity <= 0 :
            print("Số lượng phải lớn hơn 0")
            continue

        for item in cart_items :
            if item[0] == product_id :
                item[2] = new_quantity
                print("Cập nhật số lượng thành công")
                break
        else :
            print("Mã sản phẩm không tồn tại trong giỏ hàng")

    elif choice == 4 :
        product_id = input("Nhập mã sản phẩm cần xóa : ")

        for item in cart_items :
            if item[0] == product_id :
                cart_items.remove(item)
                print("Đã xóa sản phẩm khỏi giỏ hàng")
                break
        else :
            print("Mã sản phẩm không tồn tại trong giỏ hàng")

    elif choice == 5 :
        print("Thoát chương trình")
        break