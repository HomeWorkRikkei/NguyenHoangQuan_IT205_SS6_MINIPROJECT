qty_laptop = 0
qty_phone = 0
qty_tablet = 0

WARNING_THRESHOLD = 5

while True:
    print("\n" + "="*30)
    print(" HỆ THỐNG QUẢN LÝ KHO")
    print("="*30)
    print("1. Xem báo cáo tồn kho hiện tại")
    print("2. Thực hiện Nhập kho")
    print("3. Thực hiện Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    
    choice = input("Vui lòng chọn chức năng (1-5): ")
    
    if choice == '1':
        print("\n--- BÁO CÁO TỒN KHO ---")
        
        print(f"Laptop ({qty_laptop}): ", end="")
        for _ in range(qty_laptop):
            print("*", end="")
        print() 
        
        print(f"Phone ({qty_phone}): ", end="")
        for _ in range(qty_phone):
            print("*", end="")
        print()
        
        print(f"Tablet ({qty_tablet}): ", end="")
        for _ in range(qty_tablet):
            print("*", end="")
        print()
        
    elif choice == '2':
        print("\n--- NHẬP KHO ---")
        print("1. Laptop | 2. Phone | 3. Tablet")
        product_type = input("Chọn mặt hàng muốn nhập (1-3): ")
        
        if product_type in ['1', '2', '3']:
            while True:
                import_quantity = int(input("Nhập số lượng cần thêm: "))
                if import_quantity < 0:
                    print("Lỗi: Số lượng nhập không được là số âm. Vui lòng nhập lại!")
                    continue
                else:
                    break
            
            if product_type == '1':
                qty_laptop += import_quantity
            elif product_type == '2':
                qty_phone += import_quantity
            elif product_type == '3':
                qty_tablet += import_quantity
            print("=> Nhập kho thành công!")
        else:
            print("Lỗi: Loại hàng không tồn tại!")
            
    elif choice == '3':
        print("\n--- XUẤT KHO ---")
        print("1. Laptop | 2. Phone | 3. Tablet")
        product_type = input("Chọn mặt hàng muốn xuất (1-3): ")
        
        if product_type in ['1', '2', '3']:
            while True:
                export_quantity = int(input("Nhập số lượng cần xuất: "))
                if export_quantity < 0:
                    print("Lỗi: Số lượng xuất không được là số âm. Vui lòng nhập lại!")
                    continue
                else:
                    break
                
            if product_type == '1':
                if export_quantity > qty_laptop:
                    print(f"Lỗi: Không đủ hàng! (Tồn kho hiện tại: {qty_laptop})")
                else:
                    qty_laptop -= export_quantity
                    print("=> Xuất kho thành công!")
                    
            elif product_type == '2':
                if export_quantity > qty_phone:
                    print(f"Lỗi: Không đủ hàng! (Tồn kho hiện tại: {qty_phone})")
                else:
                    qty_phone -= export_quantity
                    print("=> Xuất kho thành công!")
                    
            elif product_type == '3':
                if export_quantity > qty_tablet:
                    print(f"Lỗi: Không đủ hàng! (Tồn kho hiện tại: {qty_tablet})")
                else:
                    qty_tablet -= export_quantity
                    print("=> Xuất kho thành công!")
        else:
            print("Lỗi: Loại hàng không tồn tại!")
            
    elif choice == '4':
        print("\n--- CẢNH BÁO HÀNG TỒN THẤP ---")
        has_warning = False
        
        if qty_laptop < WARNING_THRESHOLD:
            print(f"- CẦN NHẬP THÊM: Laptop (Chỉ còn {qty_laptop} cái)")
            has_warning = True
        if qty_phone < WARNING_THRESHOLD:
            print(f"- CẦN NHẬP THÊM: Phone (Chỉ còn {qty_phone} cái)")
            has_warning = True
        if qty_tablet < WARNING_THRESHOLD:
            print(f"- CẦN NHẬP THÊM: Tablet (Chỉ còn {qty_tablet} cái)")
            has_warning = True
            
        if not has_warning:
            print("=> Số lượng mọi mặt hàng đều ở mức an toàn.")
            
    elif choice == '5':
        print("\nĐã thoát chương trình quản lý kho. Hẹn gặp lại!")
        break 
        
    else:
        print("\nLỗi: Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")

    