smart_parking = []
automatic = 1

while True:
    try:
        choice = input('''
==================================
QUẢN LÝ BÃI XE - SMART PARKING
==================================
1. Check-in (Thêm xe mới)
2. Báo cáo tồn kho (Hiển thị danh sách)
3. Tìm kiếm xe
4. Check-out (Tính phí & Xóa xe)
5. Thoát chương trình
==================================
Mời bạn chọn chức năng (1-5): ''').strip()
    except Exception:
        continue

    if choice == "5":
        print('Thoát chương trình thành công!!!')
        break

    elif choice == "1":
        while True:
            plate = input('Nhập biển số xe: ').strip().upper()
            if len(plate) == 0:
                print('Biển số xe không được để trống!')
                continue

            is_duplicate = False
            for vehicle in smart_parking:
                if vehicle['plate'] == plate:
                    is_duplicate = True
                    break
            if is_duplicate:
                print('Lỗi: Biển số xe này đã tồn tại trong bãi!')
                continue
            break

        while True:
            try:
                type_input = input('Nhập loại xe (1: Xe máy, 2: Ô tô): ').strip()
                if len(type_input) == 0:
                    print('Loại xe không được để trống!')
                    continue

                vehicle_type = int(type_input)
                if vehicle_type == 1 or vehicle_type == 2:
                    break
                else:
                    print('Loại xe phải là 1 (Xe máy) hoặc 2 (Ô tô). Vui lòng nhập lại!')
            except ValueError:
                print('Lỗi kiểu dữ liệu: Vui lòng nhập số nguyên (1 hoặc 2)!')

        while True:
            try:
                time_input = input('Nhập giờ vào: ').strip()
                if len(time_input) == 0:
                    print('Giờ vào không được để trống!')
                    continue

                entry_time = int(time_input)
                if 0 <= entry_time <= 24:
                    break
                else:
                    print('Giờ vào phải nằm trong khoảng từ 0 đến 24!')
            except ValueError:
                print('Lỗi kiểu dữ liệu: Giờ vào phải là một số nguyên!')

        smart_parking.append(
            {
                'id': automatic,
                'plate': plate,
                'type': vehicle_type,
                'entry_time': entry_time
            }
        )
        automatic += 1
        print('Thêm xe vào bãi thành công!')

    elif choice == "2":
        if len(smart_parking) == 0:
            print('[Thông báo: Bãi xe hiện đang trống!]')
        else:
            header = f"{'ID':<4} | {'Biển số xe':<13} | {'Loại xe':<10} | {'Giờ vào':<7}"
            print(header)
            print('-' * len(header))
            for value in smart_parking:
                type_name = "Xe máy" if value['type'] == 1 else "Ô tô"
                print(f"{value['id']:<4} | {value['plate']:<13} | {type_name:<10} | {value['entry_time']:<7}")

    elif choice == "3":
        search_plate = input('Nhập biển số xe cần tìm: ').strip().upper()
        if len(search_plate) == 0:
            print('Biển số tìm kiếm không được để trống!')
            continue

        found_vehicle = None
        for value in smart_parking:
            if value['plate'] == search_plate:
                found_vehicle = value
                break

        if found_vehicle is not None:
            print(f"Thông tin chi tiết: {found_vehicle}")
        else:
            print(f"[Lỗi]: Không tìm thấy biển số {search_plate} trong hệ thống!")

    elif choice == "4":
        checkout_plate = input('Nhập biển số xe cần ra: ').strip().upper()
        if len(checkout_plate) == 0:
            print('Biển số xe không được để trống!')
            continue

        found_index = -1
        for index, value in enumerate(smart_parking):
            if value['plate'] == checkout_plate:
                found_index = index
                break

        if found_index == -1:
            print(f"[Lỗi]: Không tìm thấy biển số {checkout_plate} trong hệ thống!")
        else:
            vehicle = smart_parking[found_index]

            while True:
                try:
                    out_time_input = input('Nhập giờ ra: ').strip()
                    if len(out_time_input) == 0:
                        print('Giờ ra không được để trống!')
                        continue

                    exit_time = int(out_time_input)
                    if not (0 <= exit_time <= 24):
                        print('Giờ ra phải nằm trong khoảng từ 0 đến 24!')
                        continue

                    if exit_time < vehicle['entry_time']:
                        print('[Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!')
                    else:
                        break
                except ValueError:
                    print('Lỗi kiểu dữ liệu: Giờ ra phải là một số nguyên!')

            hours_spent = exit_time - vehicle['entry_time']
            if vehicle['type'] == 1:
                total_fee = hours_spent * 5000
            else:
                total_fee = hours_spent * 15000

            print(f"Tổng phí phải trả: {total_fee} VNĐ")
            smart_parking.pop(found_index)
            print(f"[Thành công]: Đã xóa xe ID {vehicle['id']} thành công!")

    else:
        print('Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.')