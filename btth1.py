gio_hang=[
    ["P001","Dien thoai iPhone 15",1,25000000],
    ["P002","Op lung Silicon",2,150000]
]
while True:
    print("\n==========================================")
    print("     SHOPEE CART MANAGEMENT SYSTEM")
    print("==========================================")
    print("1.Xem giỏ hàng")
    print("2.Thêm sản phẩm")
    print("3.Cập nhật số lượng")
    print("4.Xóa sản phẩm")
    print("5.Thoát")
    try:
        lua_chon=int(input("\nChọn chức năng(1-5):"))
    except:
        print("Lựa chọn không hợp lệ!")
        continue
    match lua_chon:
        case 1:
            if len(gio_hang)==0:
                print("Giỏ hàng đang trống.")
            else:
                tong_sl=0
                tong_tien=0
                print("\n--- CHI TIẾT GIỎ HÀNG ---")
                for i,item in enumerate(gio_hang,start=1):
                    thanh_tien=item[2]*item[3]
                    tong_sl+=item[2]
                    tong_tien+=thanh_tien
                    print(f"{i}.{item[0]} | {item[1]} | {item[2]} | {item[3]}đ | {thanh_tien}đ")
                print(f"\nTổng số lượng:{tong_sl}")
                print(f"Tổng tiền:{tong_tien}đ")
        case 2:
            ma_sp=input("Nhập mã sản phẩm:").upper()
            ten_sp=input("Nhập tên sản phẩm:")
            try:
                so_luong=int(input("Nhập số lượng:"))
                don_gia=int(input("Nhập đơn giá:"))
            except:
                print("Dữ liệu không hợp lệ!")
                continue
            if so_luong<=0 or don_gia<0:
                print("Số lượng hoặc đơn giá không hợp lệ!")
            else:
                tim_thay=False
                for item in gio_hang:
                    if item[0]==ma_sp:
                        item[2]+=so_luong
                        tim_thay=True
                        print("Đã cộng dồn số lượng.")
                        break
                if not tim_thay:
                    gio_hang.append([ma_sp,ten_sp,so_luong,don_gia])
                    print("Đã thêm sản phẩm mới.")
        case 3:
            ma_sp=input("Nhập mã sản phẩm cần cập nhật:").upper()
            tim_thay=False
            for item in gio_hang:
                if item[0]==ma_sp:
                    try:
                        so_luong_moi=int(input("Nhập số lượng mới:"))
                    except:
                        print("Dữ liệu không hợp lệ!")
                        break
                    if so_luong_moi<=0:
                        print("Số lượng không hợp lệ!")
                    else:
                        item[2]=so_luong_moi
                        print("Cập nhật thành công!")
                    tim_thay=True
                    break
            if not tim_thay:
                print("Mã sản phẩm không tồn tại.")
        case 4:
            ma_sp=input("Nhập mã sản phẩm cần xóa:").upper()
            tim_thay=False
            for item in gio_hang:
                if item[0]==ma_sp:
                    gio_hang.remove(item)
                    print("Xóa sản phẩm thành công!")
                    tim_thay=True
                    break
            if not tim_thay:
                print("Mã sản phẩm không tồn tại.")
        case 5:
            print("Thoát chương trình.")
            break
        case _:
            print("Lựa chọn không hợp lệ!")