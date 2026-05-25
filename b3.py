""" Bắt đầu chương trình

Khai báo raw_data

Lặp vô hạn:
    Hiển thị menu

    Nhập lựa chọn

    Nếu chọn 1:
        In dữ liệu gốc

    Nếu chọn 2:
        Tách danh sách nhân viên bằng "|"

        Tạo list normalized rỗng

        Duyệt từng nhân viên:
            Tách dữ liệu bằng ";"
            Xóa khoảng trắng

            Nếu đủ 4 trường:
                Chuẩn hóa ID
                Chuẩn hóa Name
                Xóa "-" trong Phone
                Chuẩn hóa Dept

                Lưu vào normalized

        In báo cáo

    Nếu chọn 3:
        Nhập mã ID cần tìm
        Chuyển thành chữ hoa

        found = False

        Duyệt từng nhân viên:
            Tách dữ liệu
            Chuẩn hóa ID

            Nếu ID trùng:
                In thông tin
                found = True
                Dừng vòng lặp

        Nếu không tìm thấy:
            In thông báo

    Nếu chọn 4:
        Thoát chương trình

    Ngược lại:
        Báo lựa chọn không hợp lệ

Kết thúc chương trình
 """

raw_data = "eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT"
while True:
    print("\n========== MENU ==========")
    print("1. Hiển thị dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print("\n--- DỮ LIỆU GỐC ---")
        print(raw_data)

    elif choice == "2":
        print("\n--- CHUẨN HÓA DỮ LIỆU ---")
        # Tách từng nhân viên
        employees = raw_data.split("|")
        normalized = []

        for emp in employees:
            parts = [p.strip() for p in emp.split(";")]
            if len(parts) == 4:
                emp_id = parts[0].upper()
                name = parts[1].title()
                phone = parts[2].replace("-", "")
                dept = parts[3].upper()
                normalized.append((emp_id, name, phone, dept))

        print("\nID\t\tName\t\tPhone\t\tDept")
        for emp in normalized:
            print(f"{emp[0]}\t{emp[1]}\t{emp[2]}\t{emp[3]}")

    elif choice == "3":
        search_id = input("Nhập mã ID cần tìm: ").upper()
        employees = raw_data.split("|")
        found = False

        for emp in employees:
            parts = [p.strip() for p in emp.split(";")]
            if len(parts) == 4:
                emp_id = parts[0].upper()
                if emp_id == search_id:
                    print("\n--- KẾT QUẢ TÌM KIẾM ---")
                    print(f"ID: {emp_id}")
                    print(f"Tên: {parts[1].title()}")
                    print(f"SĐT: {parts[2].replace('-', '')}")
                    print(f"Phòng ban: {parts[3].upper()}")
                    found = True
                    break

        if not found:
            print("Không tìm thấy nhân viên.")

    elif choice == "4":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ.")
