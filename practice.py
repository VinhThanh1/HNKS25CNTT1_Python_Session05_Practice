employee_count = int(input("Nhập số lượng nhân viên: "))

for i in range(employee_count):
    print(f"\n Nhân viên {i + 1} ")
    name = input("Nhập tên nhân viên: ")
    work_days = int(input("Nhập số ngày làm việc: "))

    if work_days != 0:
        print(f"{name}: {"*"*work_days}")

    if work_days < 0 or work_days > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if work_days == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    if work_days >= 18:
        print("Làm việc chăm chỉ")
    elif work_days < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")