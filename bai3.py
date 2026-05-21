class_count = int(input('Nhập số lượng phòng học cần kiểm tra: '))


if class_count <= 0:
    print('Số lượng phòng học không hợp lệ')
else:
    for room in range(1, class_count + 1):
        print(f'Phòng học {room}')
        row_count = int(input('Nhập số hàng ghế mỗi lớp: '))
        chair_count = int(input('Nhập số ghế mỗi hàng: '))

        if row_count <= 0 or chair_count <= 0:
            print('Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này')
            continue
        elif row_count > 10 or chair_count > 10:
            print('Phòng quá lớn. Dừng nhập dữ liệu')
            break

        for row in range (1, row_count + 1):
            for chair in range(1, chair_count + 1):
                print('*', end = '')
            print()
