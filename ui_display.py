def display_records(attendance_book):
    print("--- BẢNG CHẤM CÔNG ---")

    print(f'{"Mã NV":<10}{"Tên NV":<25}{"Giờ Vào":<10}{"Giờ Ra":<20}')
    print("-" * 65)

    for employee in attendance_book:
        clock_in, clock_out = employee["times"]

        if clock_out is None:
            clock_out = "[Đang làm việc]"

        print(f'{employee["id"]:<10} {employee["name"]:<25} {clock_in:<10} {clock_out:<20}')