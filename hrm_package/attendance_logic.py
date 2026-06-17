def clock_in(attendance_book: list) -> None:
    print("--- CHẤM CÔNG VÀO ---")
    employee_id   = input("Nhập mã nhân viên: ").strip().upper()
    employee_name = input("Nhập tên nhân viên: ").strip()
    clock_in_time = input("Nhập giờ vào (HH:MM): ").strip()

    for record in attendance_book:
        if record["id"] == employee_id:
            print(f"Lỗi: Mã nhân viên '{employee_id}' đã tồn tại trong bảng chấm công!")
            return

    new_record = {
        "id":    employee_id,
        "name":  employee_name,
        "times": (clock_in_time, None),
    }
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {employee_id} chấm công vào lúc {clock_in_time}!")


def clock_out(attendance_book: list) -> None:
    print("--- CHẤM CÔNG RA ---")
    employee_id    = input("Nhập mã nhân viên: ").strip().upper()
    clock_out_time = input("Nhập giờ ra (HH:MM): ").strip()

    for record in attendance_book:
        if record["id"] == employee_id:
            if record["times"][1] is not None:
                print(f"Lỗi: {employee_id} đã chấm công ra lúc {record['times'][1]} rồi!")
                return
            old_clock_in    = record["times"][0]
            record["times"] = (old_clock_in, clock_out_time)
            print(f"Thành công: Đã ghi nhận {employee_id} chấm công ra lúc {clock_out_time}!")
            return

    print(f"Lỗi: Không tìm thấy mã nhân viên '{employee_id}'.")