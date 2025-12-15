from model import Employee, petro
from sqlalchemy.exc import SQLAlchemyError

class Manager:
    """مدیریت عملیات CRUD مربوط به جدول employees (واسط بین View و Model)."""
    def add_emp(self, personal_no:str, first_name:str, last_name:str,national_id:str,department:str,
                position:str,employment_type:str,birth_date:str,hire_date:str,base_salary:str,status:str,
                mobile_no:str,photo_path:str)-> bool:
        """افزودن کارمند جدید. در صورت موفقیت True و در غیر این صورت False برمی‌گرداند."""
        try:
            personal_no = int(personal_no)  # ← تبدیل به عدد
            base_salary = float(base_salary)  # ← تبدیل به عدد

            emp = Employee(personal_no=personal_no,first_name=first_name,last_name=last_name,
                           national_id=national_id,department=department,position=position,
                           employment_type=employment_type,birth_date=birth_date,hire_date=hire_date
                           ,base_salary=base_salary,status=status,mobile_no=mobile_no,photo_path=photo_path)
            petro.add(emp)
            petro.commit()
            return True
        except SQLAlchemyError as e:
            # بازگردانی تغییرات در صورت خطا
            petro.rollback()
            return False

    def delete_emp(self, key_:int)-> bool:
        """حذف کارمند بر اساس id. در صورت موفقیت True و در غیر این صورت False."""
        try:
            employee = petro.query(Employee).filter(Employee.id == key_).first()
            if employee:
                petro.delete(employee)
                petro.commit()
                return True
            else:
                return False
        except SQLAlchemyError as e:
            petro.rollback()
            return False

    def update_emp(self, key_:int,first_name:str,last_name:str,national_id:str,department:str,
                   position:str,employment_type:str,birth_date:str,hire_date:str,base_salary:str,
                   status:str,mobile_no:str,photo_path:str)-> bool:
        """ویرایش اطلاعات کارمند بر اساس id. در صورت موفقیت True و در غیر این صورت False."""
        try:

            base_salary = float(base_salary)  # ← تبدیل به عدد

            employee = petro.query(Employee).filter(Employee.id == key_).first()
            if employee:
                employee.first_name = first_name
                employee.last_name = last_name
                employee.national_id = national_id
                employee.department = department
                employee.position = position
                employee.employment_type = employment_type
                employee.birth_date = birth_date
                employee.hire_date = hire_date
                employee.base_salary = base_salary
                employee.status = status
                employee.mobile_no = mobile_no
                employee.photo_path = photo_path
                petro.commit()
                return True
            else:
                return False
        except SQLAlchemyError as e:
            petro.rollback()
            return False

    def show_all_emps(self)-> list[Employee]:
        # Only reads from DB → no need for try/except unless you want extra safety
        """برگرداندن لیست همه کارمندان. در صورت خطا، لیست خالی برمی‌گرداند."""
        try:
            return petro.query(Employee).all()
        except SQLAlchemyError as e:
            return []

    def get_emp_by_id(self, key_:int)-> Employee | None:
        """برگرداندن شیء Employee با توجه به id (یا None اگر پیدا نشد/خطا داد)"""
        try:
            return petro.query(Employee).filter(Employee.id == key_).first()
        except SQLAlchemyError:
            return None

    def get_emp_by_personal_no(self, personal_no:str)-> Employee | None:
        """برگرداندن شیء Employee بر اساس شماره پرسنلی (یا None اگر پیدا نشد/خطا داد)"""
        try:
            return petro.query(Employee).filter(Employee.personal_no == personal_no).first()
        except SQLAlchemyError:
            return None