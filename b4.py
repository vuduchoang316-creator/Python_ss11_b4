

#INPUT SỐ LƯỢNG SẢN PHẨM CẦN MUA , MÃ SẢN PHẨM , SỐ LƯỢNG SẢN PHẨM CẦN THÊM , MỘT BIẾN ĐỂ LƯU TRẠNG THÁI 
# OUTPUT HIỂN THỊ DÁNH SÁCH SẢN PHẨM,BÁO CÁO THỐNG KÊ SẢN PHẨM .
# LUỒNG XỬ LÝ : 
#     SỬ DỤNG VÒNG LẶP , KIÈM THEO LIST VÀ DICT ĐỂ THỰC HIỆN CÁC CHỨC NĂNG , F STRING ĐỂ THỰC HIỆN IN SẢN PHẨM , CÁC TOÁN TỬ SỐ ĐỂ TÍNH TOÁN 
# # CÁC BƯỚC THỰC HIỆN :
# CASE 1 : HIỂN THỊ DÁNH SÁCH TỒN KHO , DÙNG FOR DUYỆT QUA LSISST VÀ IN RA CÁC SẢN PHẨM THÀNH DẠNG BẢNG 
# CASE 2 : NHẬP MÃ SẢN PHẨM CẦN MUA , SỬ DỤNG STRIP() , UPPER() ĐỂ THỰC HIỆN XÓA KHOẢNG TRẮNG VÀ VIẾT HOA DÙNG CÂU ĐIỀU KIỆN ĐỂ KIỂM TRA XEM MÃ CÓ TỒN TẠI HAY KHÔNG , DUYỆT FOR , SO SÁNH MÃ VỚI MÃ NHẬP VÀO , NẾU KHÔNG CÓ IN THÔNG BÁO LỖI KHÔNG TÌM THẤY SẢN PHẨM , NẾU CÓ CẬP NHẬT SỐ LƯỢNG , KIỂM TRA SỐ LƯỢNG PHÙ HỢP HAY KHÔNG NẾU CÓ CẬP NHẬT THÊM VÀO KHO , NẾU KHÔNG BÁO LỖI YÊU CẦU NHẬP LẠI
# CASE 3 : NHẬP MÃ SẢN PHẨM CẦN THÊM HÀNG , KIỂM TRA XEM KHỚI HAY KHÔNG NẾU KHÔNG NHẬP LẠI MÃ , NẾU CÓ TIẾP TỤC CHO NG DÙNG NHẬP SÔS SANE PHẨM CẦN THÊM , NẾU SẢN PHẨM LÀ ÂM CHO NHẬP LẠ BÁO LỖI , NẾU ĐÚNG TĂNG SỐ SẢN PHẨM TRONG KHO LÊN .
# CASE 4 IN RA BÁO CÁO GÔM TÊN SP , SỐ LƯỢNG ĐÃN BÁN VÀ TỔNG DOANH THU , NẾU CHƯA CÓ SẢN PHẨM NÀO ĐƯỢC BÁN IN RA TRỐNG .
# CASE 5 THoát

# code :

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print('''
===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình
''')
    choice = input("Nhập lựa chọn của bạn: ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng chọn lại")
        continue
    else:
        choice = int(choice)
    match choice:
        case 1:
            if product_list == []:
                print("Danh sách trống")
            else:
                print("Danh sách hiện tại: ")
                for i , value in enumerate(product_list):
                    status = ""
                    if value.get('quantity') == 0:
                        status = "Hết hàng"
                    elif value.get('quantity')<= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                    print(f"{i+1}. Mã SP: {value.get('product_id') :<10} | Tên: {value.get('product_name') :<20} | Giá: {value.get('price') :<15} | Tồn kho: {value.get('quantity') :<5} | Đã bán: {value.get('sold') :<5} | Trạng thái: {status :<10} ")
        case 2:
            input_id = input("Nhập mã sản phẩm cần mua hàng: ").strip().upper()
            check_id = False
            for i,value in enumerate(product_list):
                if input_id == value.get('product_id'):
                    check_id = True 
                    while True:
                        sell_quantity = input("Nhập số lượng sản phẩm cần mua: ")
                        if not sell_quantity.isdigit() and not sell_quantity.startswith("-"):
                            print("Số lượng không hợp lệ vui lòng nhập lại")
                            continue
                        else:
                            sell_quantity = int(sell_quantity)
                            if sell_quantity < 0 or sell_quantity > value.get('quantity'):
                                print("Số lượng đơn hàng không hợp lệ vui lòng nhập lại")
                                continue
                            else:
                                quantity = value.get('quantity') - sell_quantity
                                sold = value.get('sold') + sell_quantity
                                product_list[i]= {
                                    "product_id": value.get('product_id'),
                                    "product_name": value.get('product_name'),
                                    "price": value.get('price'),
                                    "quantity": quantity,
                                    "sold": sold
                                }
                                print("Cập nhật thành công")
                                break
            if check_id == False:
                print("Mã sản phẩm không tồn tại")
                continue                            
        case 3:
            input_id = input("Nhập mã sản phẩm cần thêm: ").strip().upper()
            check_id = False
            for i , value in enumerate(product_list):
                if input_id == value.get('product_id'):
                    check_id = True
                    while True:
                        add_quantity = input("Nhập số lượng cần thêm: ")
                        if not add_quantity.isdigit() and not add_quantity.startswith("-"):
                            print("Lựa chọn không hợp lệ")
                            continue
                        else:
                            if add_quantity < 0:
                                print("Lựa chọn không hợp lệ vui lòng nhập lại")
                                continue
                            else:
                                quantity = value.get('quantity') + add_quantity
                                product_list[i] = {
                                    "product_id": value.get('product_id'),
                                    "product_name": value.get('product_name'),
                                    "price": value.get('price'),
                                    "quantity": quantity,
                                    "sold": value.get('sold')
                                }
                                print("Cập nhật thành công")
                                break
            if check_id == False:
                print("Mã sản phẩm không tồn tại")
                continue
        case 4:
            check_sold = False
            total_amount = 0
            max_product= product_list[0]
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for i, value in enumerate(product_list):
                product_max = ""
                if value.get('sold') > 0:
                    check_sold = True
                    total_amount += value.get('sold')*value.get('price')
                    print(f"{i + 1}. {value.get('product_name') :<15} | Đã bán: {value.get('sold') :<5} | Doanh thu: {value.get('price') * value.get('sold') :<20}")
                    if value.get('sold') > max_product.get('sold'):
                        max_product = value
            print(f"Tổng doanh số là: {total_amount}")
            print(f"Sản phẩm bán chạy nhất: {max_product['product_name']}")
            if check_sold == False:
                print("Chưa có doanh thu phát sinh")
                continue
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ vui lòng chọn lại")