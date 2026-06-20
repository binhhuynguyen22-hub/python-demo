class Employee():
    def __init__(self, id, name, salary_day, works_day, allowance,total_income = 0,income_type =""):
        self.id = id
        self.name = name
        self.salary_day = salary_day
        self.works_day = works_day
        self.allowance = allowance
        self.total_income = total_income
        self.income_type = income_type

        self.calculate_income()
        self.classify_income()

    def calculate_income(self):
        self.total_income = (self.salary_day * self.works_day) + self.allowance
    def classify_income(self):
        if self.total_income < 9000000:
            self.income_type = "Thấp"
        elif 9000000 <= self.total_income < 15000000:
            self.income_type = "Trung bình"
        elif 15000000 <= self.total_income <30000000:
            self.income_type = "Khá"
        elif self.total_income >= 30000000:
            self.income_type = "Cao" 

class EmployeeManager:
    def __init__(self):
        self.employees = [Employee("NV01", "Harry", 500000, 26, 1000000)]
    def add_employee(self):
        print("Thêm nhân viên")
        input_id = input("Nhập mã nhân viên: ").strip().upper()
        if input_id =="":
            print("K dc để trống")
            return
        for item in self.employees:
            if input_id == item.id:
                print("Mã nhân viên đã tồn tại")
                return
        input_name = input("Nhập tên nhân viên: ").strip().title()
        if input_name == "":
            print("K dc để rỗng")
            return
        input_salary_day = int(input("Nhập lương ngày: "))
        if input_salary_day < 0:
            print("Không hợp lệ")
            return
        input_works_day = int(input("Nhập ngày công: "))
        if not (0 <= input_works_day <= 31):
            print("K hopej lệ")
            return
        input_allowance = int(input("Nhập phụ cấp: "))
        if input_allowance <0:
            print("k hợp lệ")
            return

        new_employee = Employee(
            input_id,input_name,input_salary_day,input_works_day,input_allowance
        )
        self.employees.append(new_employee)
        print("thêm nhân viên thành công")


    def show_all(self):
        if self.employees == []:
            print("danh sách rỗng")
            return
        print("Danh sách nhân viên")
        print(f"{'Mã NV':<5} | {'Họ tên':<20} | {'Lương ngày':<12} | {'Số ngày công':<12} | {'Phụ cấp':<12} | {'Tổng thu nhập':<15} | {'Loại thu nhập'}")
        print("="*105)
        for emp in self.employees:
            print(f"{emp.id:<5} | {emp.name:<20} | {emp.salary_day:<12} | {emp.works_day:<12} | {emp.allowance:<12} | {emp.total_income:<15} | {emp.income_type}")
    def update_employee(self):
        check = False
        input_update_id = input("Nhập mã nhân viên cần update: ").strip().upper()
        for item in self.employees:
            if item.id == input_update_id:
                check = True
                new_salary = int(input("Nhập lương ngày mới: "))
                if new_salary <0:
                    print("k hợp lệ")
                    return
                new_works_day = int(input("Nhập ngày công mới: "))
                if not (0 <= new_works_day <= 31):
                    print("K hợp lệ")
                    return
                new_allowance = int(input("Nhập phụ cấp mới: "))
                if new_allowance <0:
                    print("K hợp lệ")
                    return

                item.salary_day = new_salary
                item.works_day = new_works_day
                item.allowance = new_allowance
                item.calculate_income()
                item.classify_income()
                print("Cập nhật thành công")
        if check == False:
            print("Mã nhân viên không tồn tại")
    def delete_employee(self):
        check = False
        input_del_id = input("Nhập mã nhân viên cần xóa: ").strip().upper()
        if input_del_id == "":
            print("không dc để trống")
            return
        for item in self.employees:
            if input_del_id == item.id:
                check = True
                choice = input("Bạn có chắc muốn xóa: ").upper()
                if choice == "Y":
                    self.employees.remove(item)
                    print("Xóa thành công")
                elif choice == "N":
                    break
                else:
                    print("Lựa chọn k hợp lệ")
        if check == False:
            print("Mã nhân viên không tồn tại")
    def search_employee(self):
        check = False
        keyword = input("Nhập họ tên nhân viên cần tìm: ").strip().lower()
        if keyword =="":
            print("Không được để trống tên")
            return
        for item in self.employees:
            if keyword in item.name.lower():
                check = True
                print(f"Tìm thấy nhân viên: {keyword}")
                print(f"{item.id} | {item.name} | {item.salary_day} | {item.works_day} | {item.allowance} | {item.total_income} | {item.income_type}")

        if check == False:
            print(f"Không tìm thấy nhân viên có tên: {keyword}")
    def statistics(self):
        thap = 0
        trung_binh = 0
        kha = 0
        cao = 0

        for item in self.employees:
            if item.income_type == "Thấp":
                thap +=1
            if item.income_type == "Trung bình":
                trung_binh +=1
            if item.income_type == "Khá":
                kha +=1
            if item.income_type == "Cao":
                cao +=1
        print(f"Thấp: {thap}")
        print(f"Trung bình: {trung_binh}")
        print(f"Khá: {kha}")
        print(f"Cao: {cao}")

def main():
    manager = EmployeeManager()
    choice = 0
    while choice != 6:
        print('''================ MENU ================
1. Hiển thị danh sách nhân viên
2. Thêm nhân viên mới
3. Cập nhật nhân viên
4. Xóa nhân viên
5. Tìm kiếm nhân viên
6. Thoát
=====================================
''')
        choice = input("Chọn chức năng: ")
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_employee()
            case "3":
                manager.update_employee()
            case "4":
                manager.delete_employee()
            case "5":
                manager.search_employee()
            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý nhân sự!")
                break
            case _:
                print("Vui lòng nhập đúng chức năng")
if __name__ == "__main__":
    main()