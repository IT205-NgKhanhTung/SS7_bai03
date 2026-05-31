transaction = "  nguyEn van a | PYTHON-01 | 2500000 | paid "

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

formatted_amount = f"{amount:,} VND"

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {formatted_amount}")
print(f"Trạng thái: {status}")
