rooms = int(input("Nhập số lượng phòng: "))
if rooms <= 0:
    print("Số lượng phòng học không hợp lệ")
    exit()

for i in range(1, rooms + 1):
    row = int(input("Nhập số hàng ghế: "))
    col = int(input("Nhập số cột: "))
    if row <= 0 or col <= 0:
        print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
        continue
    elif row > 10 or col > 10:
        print("Phòng quá lớn. Dừng nhập dữ liệu")
        exit()
    print(f"Sơ đồ phòng số {i}: ")
    for r in range(row):
        for c in range (col):
            print("*", end = "")
        print()