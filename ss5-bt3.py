
# HỆ THỐNG IN SƠ ĐỒ CHỖ HỌC

# Nhập số lượng phòng học
room_count = int(input("Nhập số lượng phòng học: "))

# Edge Case 1:
# Kiểm tra số lượng phòng không hợp lệ
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")

else:
    # Duyệt từng phòng học
    for room in range(1, room_count + 1):

        print(f"\n--- Phòng học {room} ---")

        # Nhập số hàng ghế
        row_count = int(input("Nhập số hàng ghế: "))

        # Nhập số ghế trên mỗi hàng
        seat_count = int(input("Nhập số ghế trên mỗi hàng: "))

    
        # Edge Case 2:
        # Dữ liệu phòng học không hợp lệ
    
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

    
        # Edge Case 3:
        # Phòng quá lớn
    
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

    
        # In sơ đồ chỗ ngồi
    
        print("\nSơ đồ chỗ ngồi:")

        for row in range(row_count):
            print("*" * seat_count)