grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("bảng điểm sinh viên")
    print(f"{'ma sv'} {'ten hoc sinh'} {'toan'} {'anh'} {'dtb'}")
    for student in book:
        math_score = student["info"][0]
        english_score = student["info"][1]
        avg = (math_score + english_score) / 2
        print( f"{student['id']} " f"{student['name']} " f"{math_score} " f"{english_score} " f"{avg}" )

def add_student(book):
    while True:
        ma=input("nhập mã học sinh: ")
        flag = 1
        for i in book:
            if i["id"] == ma:
                print("mã hs đã tồn tại vui long nhập mã khác")
                flag = 0
                break
        if flag == 1:
            name = input("nhập tên học sinh: ")
            new_math = float(input("nhập điểm tiếng toán:"))
            new_eng = float(input("nhập điểm tiếng anh:"))
            book.append(
                {"id": ma, "name": name, "infor":(new_math, new_eng)}
            )
            print(f"in ra thành công{ma}")
            break
def update_scores(book):
    while True:
        ma=input("nhập mã học sinh can cap nhat ")
        flag = 0
        for i in book:
            if i["id"] == ma:
                new_math = float(input("nhập điểm tiếng toán moi:"))
                new_eng = float(input("nhập điểm tiếng anh moi:"))
                i["info"] = (new_math, new_eng)
                print("cập nhật điểm thành công")
                flag = 1
                break
        if not flag:
            print("không tìm thấy sinh viên")
            break
def delete_student(book):
    while True:
        ma=input("nhập mã học sinh can xoá ")
        flag = 0
        for i in book:
            if i["id"] == ma:
                book.remove(i)
                print("xoá sinh viên thành công")
                flag = 1
                break
        if not flag:
            print("không tim thấy sinh viên")
            break   

if __name__ =="__main__":
    while True:
        print("""
        === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
        1. Xem bảng điểm học sinh
        2. Thêm hồ sơ học sinh mới
        3. Cập nhật điểm số
        4. Xóa hồ sơ học sinh
        5. Thoát chương trình
        ================================
        """)
        choice = int(input("Chọn chức năng (1-5): "))
        match choice:
            case 1:
                display_grades(grade_book)
            case 2:
                add_student(grade_book)
            case 3:
                update_scores(grade_book)
            case 4:
                delete_student(grade_book)
            case 5:
                print("thoát chương trình")
                break
            case _:
                print("lựa chọn không phù hợp")
                break