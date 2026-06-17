def display_records(attendance_book: list) -> None:
    print("--- BẢNG CHẤM CÔNG ---")
    print(f"{'Mã NV':<6} | {'Tên Nhân Viên':<22} | {'Giờ Vào':<8} | Giờ Ra")
    print("-" * 56)
    for record in attendance_book:
        clock_in  = record["times"][0]
        clock_out = record["times"][1] if record["times"][1] else "[Đang làm việc]"
        print(f"{record['id']:<6} | {record['name']:<22} | {clock_in:<8} | {clock_out}")
    print("-" * 56)