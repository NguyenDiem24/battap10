import json

# Tạo dữ liệu nhân viên ban đầu
initial_data = {
    "s1": {
        "id": 1001,
        "name": "than thi det",
        "email": "det@gmail.com",
        "dept": "r&d",
        "salary": 5000
    },
    "s2": {
        "id": 1002,
        "name": "tran van coi",
        "email": "coi@hotmail.com",
        "dept": "acc",
        "salary": 4000
    },
    "s3": {
        "id": 1003,
        "name": "Hoang thi men",
        "email": "men@gmail.com",
        "dept": "r&d",
        "salary": 3000
    }
}


with open('employees.json', 'w', encoding='utf-8') as file:
    json.dump(initial_data, file, indent=4, ensure_ascii=False)

print("Đã tạo file employees.json với dữ liệu ban đầu")

with open('employees.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

new_employees = {
    "s4": {
        "id": 1004,
        "name": "Nguyễn Văn An",
        "email": "an.nguyen@gmail.com",
        "dept": "acc",
        "salary": 4500
    },
    "s5": {
        "id": 1005,
        "name": "Trần Thị Bình",
        "email": "binh.tran@yahoo.com",
        "dept": "r&d",
        "salary": 3500
    },
    "s6": {
        "id": 1006,
        "name": "Nguyễn Hoàng Nam",
        "email": "nam.nguyen@gmail.com",
        "dept": "marketing",
        "salary": 4200
    }
}

data.update(new_employees)

with open('employees.json', 'w', encoding='utf-8') as file:
    json.dump(data, file, indent=4, ensure_ascii=False)

print("Đã thêm nhân viên mới vào file employees.json")