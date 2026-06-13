from datetime import datetime

def evaluate_flex_time(attendance_book):
    for employee in attendance_book:
        clock_in, clock_out = employee["times"]
        if clock_out is None:
            print(employee["id"], "- Chưa chấm công ra")
            continue
        in_time = datetime.strptime(clock_in, "%H:%M")
        out_time = datetime.strptime(clock_out, "%H:%M")
        limit_time = datetime.strptime("10:00", "%H:%M")
        if in_time > limit_time:
            print(employee["id"], "- Vi phạm: Đến muộn quá 90 phút")
        else:
            total_hours = (
                out_time - in_time
            ).total_seconds() / 3600
            if total_hours < 9:
                print(employee["id"],"- Vi phạm: Chưa đủ 9 tiếng")
            else:
                print(employee["id"],"- Hợp lệ: Hoàn thành ca làm việc")