total_revenue = 0
target_days = 0

for target in range(1, 8):
    revenue = int(input(f"Nhập doanh thu Ngày {target}: "))

    # Cộng dồn doanh thu
    total_revenue += revenue

    # Kiểm tra ngày đạt mục tiêu
    if revenue >= 5000000:
        target_days += 1

# doanh thu trung bình
average_revenue = total_revenue / 7
# In kết quả
print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tổng doanh thu cả tuần:", total_revenue, "VND")
print("Doanh thu trung bình mỗi ngày:", int(average_revenue), "VND")
print("Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND):", target_days, "ngày")