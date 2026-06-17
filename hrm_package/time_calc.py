from datetime import datetime as dt


STANDARD_IN  = dt.strptime("08:30", "%H:%M")
LATE_LIMIT   = dt.strptime("10:00", "%H:%M")
WORK_HOURS   = 9


def evaluate_flex_time(attendance_book: list) -> None:
    print("--- ĐÁNH GIÁ VI PHẠM FLEX-TIME ---")

    has_data = False
    for record in attendance_book:
        clock_in  = record["times"][0]
        clock_out = record["times"][1]

        if clock_in is None or clock_out is None:
            print(f"{record['id']} - Bỏ qua: Chưa đủ dữ liệu giờ ra.")
            continue

        has_data     = True
        time_in      = dt.strptime(clock_in,  "%H:%M")
        time_out     = dt.strptime(clock_out, "%H:%M")
        worked_hours = (time_out - time_in).seconds / 3600

        if time_in > LATE_LIMIT:
            print(f"{record['id']} - Vi phạm: Đến muộn quá 90 phút.")
        elif worked_hours < WORK_HOURS:
            print(f"{record['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"{record['id']} - Hợp lệ: Hoàn thành ca làm việc.")

    if not has_data:
        print("Không có bản ghi nào đủ dữ liệu để đánh giá.")