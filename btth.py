sample_employees = [
        {'id': 101, 'name': 'Nguyễn Văn A', 'salary': 80000000},
    ]
next_id = 102
while True:
    print("---------------------------------------------")
    print("\n===== Quan Ly Nhan Su - Staff Manager =====")
    print("---------------------------------------------")
    print("1. Them nhan vien moi") 
    print("2. Danh sach nhan vien")
    print("3. Tim kiem nhan vien theo ma nhan vien")
    print("4. Xoa nhan vien khoi he thong")
    print("5. Thoát chuong trinh")
    print("---------------------------------------------")

    try:
        choice = int(input("Chon chuc nang (1-5): "))
    except ValueError:
        print("Gia tri nhap vao khong hop le. Vui long nhap so nguyen.")
        continue

    if choice == 1:

        print("Ban chon chuc nang 1: Them nhan vien moi")
        while True:
            name = input("Nhap ten nhan vien: ").strip()
            if name == "":
                print("Ten khong duoc de trong. Vui long nhap lai.")
                continue
            break

        while True:
            s = input("Nhap muc luong (so, VND): ").strip()
            try:
                salary = float(s)
                if salary <= 0:
                    print("Muc luong phai la so duong. Vui long nhap lai.")
                    continue
            except ValueError:
                print("Gia tri luong khong hop le. Vui long nhap lai.")
                continue
            break

        employee = {'id': next_id, 'name': name, 'salary': salary}
        sample_employees.append(employee)
        print(f"Thêm nhân viên thành công! ID: {next_id}")
        next_id += 1

    elif choice == 2:
        print("Ban chon chuc nang 2: Danh sach nhan vien")
        if not sample_employees:
            print("Danh sach nhan vien trong he thong dang rong.")
        else:
            print(f"{'ID':<4} {'Tên':<25} {'Lương':>15}")
            print('-' * 50)
            total = 0
            for employee in sample_employees:
                salary = float(employee.get('salary', 0))
                total += salary
                print(f"{employee['id']:<4} {employee['name']:<25} {salary:>15,.0f} đ")
            print('-' * 50)
    
    elif choice == 3:
        print("Ban chon chuc nang 3: Tim kiem nhan vien theo ma nhan vien")
    elif choice == 4:
        print("Ban chon chuc nang 4: Xoa nhan vien khoi he thong")
    elif choice == 5:
        print("That chuong trinh. Tam biet!")
        break
    else:
        print("Lua chon khong hop le. Vui long chon lai.")
