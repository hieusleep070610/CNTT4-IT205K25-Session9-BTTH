branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 
failed_branches = []
while True:
    choice = input("""===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn(1-4):""")
    if choice == "1":
        total = sum(daily_revenues)
        print("--- BÁO CÁO DOANH THU TỔNG HỢP ---")
        print(f"{'Tên Cơ Sở':<25} | {'Doanh Thu':<15} | {'Trạng Thái'}")
        print("-"*50)
        for i in range(0,len(branch_names)):
            if target_achieved[i] == True:
                status = "Đạt"
            else:
                status = "Không Đạt"
            print(f"{branch_names[i]:<25} | {daily_revenues[i]:<15} | {status}")
        print("-"*50)
        print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total} VND")
    elif choice == "2":
        max_index = daily_revenues.index(max(daily_revenues))
        min_index = daily_revenues.index(min(daily_revenues))

        print("--- THỐNG KÊ CƠ SỞ NỔI BẬT --- ")
        print(f"Cơ sở có danh thu CAO NHẤT:{branch_names[max_index]} ({daily_revenues[max_index]})")
        print(f"Cơ sở có danh thu THẤP NHẤT:{branch_names[min_index]} ({daily_revenues[min_index]})")
    elif choice == "3":
        print("--- DANH SÁCH CƠ SƠ CẦN HỖ TRỢ TRA CƯU ĐƯỢC ---")
        for i in range(0,len(branch_names)):
            if target_achieved[i] == False:
                failed_branches.append(f"{branch_names[i]}")
        print(failed_branches)
    elif choice == "4":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ")

    

    
