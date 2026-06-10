inventory_list = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory_list):
    if len(inventory_list) == 0:
        print("Kho hàng hiện đang trống!")
    
    print(" --DANH SÁCH HÀNG TỒN KHO-- ")
    print(f"{'ID':<5} | {'Tên hàn hóa':<15} | {'Số lượng tồn':<10}")
    for pro in inventory_list:
        r_id = pro['id']
        r_name = pro['name']
        r_quantity = pro['quantity']
        print(f"{r_id:<5} | {r_name:<15} | {r_quantity:<10}")

def add_item(inventory_list):
    while True:
        input_id = input("Nhập vào mã sản phẩm cần thêm: ").strip().upper()
        if not input_id:
            print("MÃ sản phẩm không để trống!!!")
            continue
        else:
            break
    while True:
        input_name = input("Nhập tên sản phẩm mới: ").strip()
        if not input_name:
            print("Tên sản phẩm không được để trống!!!")
            continue
        else:
            break
    while True:
        try:
            input_qty = int(input("Nhập số lượng tồn kho: "))
            if input_qty <= 0:
                print("Vui lòng nhập số nguyên lớn hơn 0!!!")
                continue
            else:
                break
        except ValueError:
            print("Vui lòng nhập đúng định dạng!!!")
            continue
    
    inventory_list.append({
        'id' : input_id,
        'name' : input_name,
        'quantity': input_qty
    });

    print(f"Thêm hàng hóa vào kho thành công!!!")

def update_quantity(inventory_list):
    s_id = input("Nhập vào mã hàng cần cập nhật: ").strip().upper()
    found_pro = None
    for pro in inventory_list:
        if pro['id'] == s_id:
            found_pro = pro
            break
    if not found_pro:
        print(f"Không tìm thấy mã {found_pro['name']} trong kho!!! ")
        return
    
    while True:
        try:
            found_pro['quantity'] = int(("Cập nhật số lượng hàng trong kho: "))
            if found_pro <= 0:
                print("Nhập hàng lớn hơn 0")
                continue
            else:
                break
        except ValueError:
            continue
    print(f"Tìm thấy hàng hóa : {found_pro['name']} số lượng hiện tại : {found_pro['quantity']:,}")
def main():
    while True:
        print(" QUẢN LÝ KHO HÀNG ")
        print("="*40)
        print("1.Xem danh sách hang tồn kho")
        print("2. nhập thêm hàng hóa mới")
        print("3.Cập nhật số lượng tồn kho theo ID")
        print("4.Thoát")

        choice = input("Nhập lựa chọn của bạn(1->5): ").strip()

        if choice not in ['1','2','3','4','5']:
            print("Lựa chọn không hợp lệ!!!")
            continue
        if choice == '1':
            show_inventory(inventory_list)
        elif choice == '2':
            add_item(inventory_list);
        elif choice == "3":
            update_quantity(inventory_list)
        elif choice == "4":
            print("thoát chương trình!!!")
            break
        else:
            print("Nhập không đúng định dạng, vui lòng nhập lại")
if __name__ == "__main__":
    main()
    