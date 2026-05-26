branch_names = [
    "Highlands Nhà Thờ",
    "Highlands Bà Triệu",
    "Highlands Nguyễn Du",
    "Highlands Landmark 81",
    "Highlands Trần Hưng Đạo"
]

daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]

target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh cao nhất / thấp nhất")
    print("3. Lọc danh sách cơ sở kém")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print("\n===== BÁO CÁO DOANH THU =====")

        total = 0

        for i in range(len(branch_names)):
            status = "Đạt" if target_achieved[i] else "Không Đạt"

            print(
                branch_names[i],
                "-",
                daily_revenues[i],
                "VND -",
                status
            )

            total += daily_revenues[i]

        print("\nTỔNG DOANH THU:", total, "VND")

    elif choice == "2":
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)

        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)

        print("\n===== THỐNG KÊ =====")

        print(
            "Cơ sở doanh thu cao nhất:",
            branch_names[max_index],
            "-",
            max_revenue,
            "VND"
        )

        print(
            "Cơ sở doanh thu thấp nhất:",
            branch_names[min_index],
            "-",
            min_revenue,
            "VND"
        )

    elif choice == "3":
        failed_branches = []

        for i in range(len(branch_names)):
            if target_achieved[i] == False:
                failed_branches.append(branch_names[i])

        print("\n===== DANH SÁCH CƠ SỞ KÉM =====")
        print(failed_branches)

    elif choice == "4":
        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break

    else:
        print("[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại số từ 1 đến 4!")