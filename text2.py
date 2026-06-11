inventory_list = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory_list):
    if len(inventory_list) == 0:
        print("Kho hàng hiện đang trống!")
        return # Dừng hàm tại đây nếu kho trống
    
    print("—— DANH SÁCH HÀNG TỒN KHO ——")
    # Định dạng cột căn lề đều nhau giống ảnh mẫu
    print(f"{'ID':<8} | {'Tên hàng hóa':<20} | {'Số lượng tồn'}")
    print("-" * 50)
    for pro in inventory_list:
        print(f"{pro['id']:<8} | {pro['name']:<20} | {pro['quantity']}")
    print("-" * 50)

def add_item(inventory_list):
    print("—— NHẬP HÀNG HÓA MỚI ——")
    
    # Validate ID
    msg_id = "Nhập mã hàng hóa (ID): "
    while True:
        input_id = input(msg_id).strip()
        if not input_id:
            msg_id = "Mã hàng hóa không được để trống! Nhập lại: "
            continue
        break
    
    # Validate Tên
    msg_name = "Nhập tên hàng hóa: "
    while True:
        input_name = input(msg_name).strip()
        if not input_name:
            msg_name = "Tên hàng hóa không được để trống! Nhập lại: "
            continue
        break
        
    # Validate Số lượng
    msg_qty = "Nhập số lượng tồn kho: "
    while True:
        try:
            input_qty = int(input(msg_qty))
            if input_qty <= 0:
                msg_qty = "Số lượng phải lớn hơn 0! Nhập lại: "
                continue
            break
        except ValueError:
            msg_qty = "Vui lòng nhập đúng định dạng số! Nhập lại: "
            continue
    
    # Thêm vào danh sách kho
    inventory_list.append({
        'id': input_id,
        'name': input_name,
        'quantity': input_qty
    })
    print("Thêm hàng hóa vào kho thành công!")

def update_quantity(inventory_list):
    print("—— CẬP NHẬT SỐ LƯỢNG TỒN KHO ——")
    s_id = input("Nhập mã hàng hóa cần sửa: ").strip()
    
    found_pro = None
    for pro in inventory_list:
        if pro['id'].upper() == s_id.upper():
            found_pro = pro
            break
            
    if not found_pro:
        print(f"Không tìm thấy hàng hóa có mã [{s_id}]!")
        return
    
    # In thông tin hàng hóa tìm thấy trước khi yêu cầu nhập số lượng mới
    print(f"Tìm thấy hàng hóa: {found_pro['name']} (Số lượng hiện tại: {found_pro['quantity']})")
    
    msg_qty = "Nhập số lượng mới: "
    while True:
        try:
            new_qty = int(input(msg_qty))
            if new_qty <= 0:
                msg_qty = "Số lượng phải lớn hơn 0! Nhập lại: "
                continue
            break
        except ValueError:
            msg_qty = "Vui lòng nhập đúng định dạng số! Nhập lại: "
            continue
            
    # Cập nhật lại số lượng thực tế
    found_pro['quantity'] = new_qty
    print("Cập nhật số lượng thành công!")

def main():
    while True:
        print("\n==========================================")
        print("   QUẢN LÝ KHO HÀNG - GROCERY STORE")
        print("==========================================")
        print("1. Xem danh sách hàng tồn kho")
        print("2. Nhập thêm hàng hóa mới")
        print("3. Cập nhật số lượng tồn kho theo ID")
        print("4. Thoát chương trình")
        print("==========================================")
        
        choice = input("Mời bạn chọn chức năng (1-4): ").strip()
        print() # Xuống dòng cho thoáng giao diện
        
        if choice == '1':
            show_inventory(inventory_list)
        elif choice == '2':
            add_item(inventory_list)
        elif choice == '3':
            update_quantity(inventory_list)
        elif choice == '4':
            print("Cảm ơn bạn đã sử dụng phần mềm!")
            print("[Chương trình kết thúc]")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại từ 1 đến 4.")

if __name__ == "__main__":
    main()