grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    if len(book) == 0:
        print("Danh sách rỗng!!!")
        return
    print("----------------BẢNG ĐIỂM HỌC SINH -----------------")
    print(f"{'Mã SV':<5} : {"Tên Học Sinh":<15} | {"Điểm TOán":<10} | {"Điểm Anh":<10} | {'ĐTB':<5}")
    for student in book:
        r_id = student['id']
        r_name = student['name']
        r_math = student['info'][0]
        r_english = student['info'][1]
        aver = (r_math + r_english) / 2

        print(f"{r_id:<5} | {r_name:<15} | {r_math:<10} | {r_english:<10} | {aver:<5}")

def  add_student(book):
    while True:
        s_id = input("Nhập vào mã học viên: ").strip().upper()
        if not s_id:
            print("Không được để trống!!")
            continue
        is_Dup = False
        for stu in book:
            if stu['id'] == s_id:
                is_Dup = True
                continue
        if is_Dup: 
            print("Mã học viên đã tồn tại!!!")
        else:
            break
    
    new_name = input("Nhập vào tên mới: ").strip().title()
    if not new_name:
        print("Tên học viên không để trống")
        return 
    while True:
        try:
            new_math = float(input("Nhập vào điểm toán: "))
            if 0 <= new_math <= 10:
                break
            else:
                continue
        except ValueError:
            continue

    while True:
        try:
            new_english = float(input("Nhập vào điểm anh: "))
            if 0 <= new_english <= 10:
                break
            else:
                continue
        except ValueError:
            continue
    scores_tuple = (new_math , new_english)
    book.append({
        'id' : s_id,
        'name' : new_name,
        'info' : scores_tuple
    })        
    print("Thêm sinh viên thành công!!!")

def update_scores(book):
    s_id = input("Nhập vào mã sinh viên: ").strip().upper()
    for stu in book:
        if stu['id'] == s_id:
            while True:
                try:
                    new_math = float(input("Nhập vào điểm toán: "))
                    if 0 <= new_math <= 10:
                        break
                    else:
                        print("Vui lòng nhập tù 1->10")
                        continue
                except  ValueError:
                    continue

            while True:
                try:
                    new_english = float(input("Nhập vào điểm anh: "))
                    
                    if 0 <= new_math <= 10:
                        break
                    else:
                        print("Vui lòng nhập tù 1->10")
                        continue
                except  ValueError:
                    continue    
            stu['info'] = (new_math,new_english)
            return
    print(f"không tìm thấy sinh viên mã {s_id}")   

def delete_student(book):
    while True:
        s_id = input("Nhập vào mã học viên: ").strip().upper()
        if not s_id:
            print("Mã không được để trống!!!")
            continue
        else:
            break

    for stu in book:
        if stu['id'] == s_id:
            book.remove(stu)
            print(f"Xóa thành công {s_id}")
            return
    print(f"không tìm thấy học viên {s_id}")
               

def main():
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
        print("1. Xem bảng điểm học sinh")
        print("2. Thêm hồ sơ học sinh mới")
        print("3. Cập nhật điểm số")
        print("4. Xóa hồ sơ học sinh")
        print("5. Thoát chương trình")
        print("================================")
        
        choice = input("Chọn chức năng (1-5): ")
        
        if choice == '1':
            display_grades(grade_book)
        elif choice == '2':
            add_student(grade_book)
        elif choice == '3':
            update_scores(grade_book)
        elif choice == '4':
            delete_student(grade_book)
        elif choice == '5':
            print("Đang thoát chương trình...")
            break 
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")

if __name__ == "__main__":
    main()