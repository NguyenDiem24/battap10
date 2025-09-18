import json
import re


# Hàm đọc file JSON
def read_json_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"File {filename} không tồn tại")
        return {}


# Hàm tính tổng lương theo phòng ban
def calculate_dept_salary(data, dept_name):
    total_salary = 0
    for emp_id, emp_info in data.items():
        if emp_info['dept'].lower() == dept_name.lower():
            total_salary += emp_info['salary']
    return total_salary


# Hàm đếm số người họ Nguyễn
def count_nguyen_lastname(data):
    count = 0
    for emp_id, emp_info in data.items():
        if emp_info['name'].lower().startswith('nguyễn') or emp_info['name'].lower().startswith('nguyen'):
            count += 1
    return count


# Hàm đếm số người dùng Gmail
def count_gmail_users(data):
    count = 0
    for emp_id, emp_info in data.items():
        if emp_info['email'].endswith('@gmail.com'):
            count += 1
    return count


# Hàm thống kê số nhân viên theo phòng ban
def count_employees_by_dept(data):
    dept_count = {}
    for emp_id, emp_info in data.items():
        dept = emp_info['dept']
        dept_count[dept] = dept_count.get(dept, 0) + 1
    return dept_count


# Hàm tính lương trung bình
def calculate_avg_salary(data):
    total_salary = 0
    count = len(data)
    for emp_id, emp_info in data.items():
        total_salary += emp_info['salary']
    return total_salary / count if count > 0 else 0


# Hàm tìm người có lương cao nhất
def find_highest_salary_employee(data):
    highest_salary = 0
    highest_emp = None
    for emp_id, emp_info in data.items():
        if emp_info['salary'] > highest_salary:
            highest_salary = emp_info['salary']
            highest_emp = emp_info
    return highest_emp


# Chương trình chính
if __name__ == "__main__":
    filename = "employees.json"
    employee_data = read_json_file(filename)

    if not employee_data:
        print("Không có dữ liệu để thống kê")
        exit()

    print("\n=== THỐNG KÊ NHÂN SỰ ===")

    # 1. Tính tổng lương của phòng ban R&D
    rnd_total_salary = calculate_dept_salary(employee_data, "r&d")
    print(f"1. Tổng lương phòng R&D: ${rnd_total_salary}")

    # 2. Đếm số người họ Nguyễn
    nguyen_count = count_nguyen_lastname(employee_data)
    print(f"2. Số người họ Nguyễn: {nguyen_count}")

    # 3. Đếm số người dùng Gmail
    gmail_count = count_gmail_users(employee_data)
    print(f"3. Số người dùng Gmail: {gmail_count}")

    # 4. Thống kê số nhân viên theo phòng ban
    dept_stats = count_employees_by_dept(employee_data)
    print("4. Số nhân viên theo phòng ban:")
    for dept, count in dept_stats.items():
        print(f"   - {dept}: {count} nhân viên")

    # 5. Tính lương trung bình
    avg_salary = calculate_avg_salary(employee_data)
    print(f"5. Lương trung bình: ${avg_salary:.2f}")

    # 6. Tìm người có lương cao nhất
    highest_paid = find_highest_salary_employee(employee_data)
    print(f"6. Người có lương cao nhất: {highest_paid['name']} (${highest_paid['salary']})")

    # 7. Hiển thị toàn bộ dữ liệu
    print("\n7. Toàn bộ dữ liệu nhân viên:")
    print(json.dumps(employee_data, indent=4, ensure_ascii=False))