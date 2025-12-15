from tkinter import *
from tkinter import ttk,filedialog,messagebox
from controller import Manager
from PIL import Image, ImageTk
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"

# نمونه‌ی کنترلر (Manager)
manager = Manager()

# window dashboard ، پنجره اصلی داشبورد :
main_window = Tk()

# متغیر سراسری Treeview (بعد از ساخت پنجره لیست مقداردهی می‌شود)
emp_tree = None

# استایل‌های گرافیکی برنامه (Style)
# شامل : Treeview + Combobox

# استایل Treeview
style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Custom.Treeview",
    background="#F3F4F6",      # پس‌زمینه ردیف‌ها
    foreground="#00334E",      # رنگ متن ردیف‌ها
    fieldbackground="#F3F4F6"  # پس‌زمینه فضای جدول
)

style.configure(
    "Custom.Treeview.Heading",
    background="#00334E",      # رنگ هدر ستون‌ها
    foreground="white",        # رنگ متن هدر
    font=("IRANSansWeb", 11, "bold")
)

style.map(
    "Custom.Treeview",
    background=[("selected", "#005F73")],
    foreground=[("selected", "white")]
)
# استایل Combobox
style.configure(
    "TCombobox",
    foreground="#00334E",      # رنگ متن
    fieldbackground="white",   # پس‌زمینه داخل کادر
    background="white",        # پس‌زمینه کلی
)

style.map(
    "TCombobox",
    fieldbackground=[("readonly", "white")],
    selectbackground=[("readonly", "white")],
    selectforeground=[("readonly", "#00334E")]
)

# تنظیمات پنجره داشبورد
main_window.resizable(False, False)
main_window.update_idletasks()
screen_width = main_window.winfo_screenwidth()
screen_height = main_window.winfo_screenheight()
window_width = 1366
window_height = 768
x = (screen_width // 2) - (window_width // 2)
y = (screen_height // 2) - (window_height // 2)
main_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
main_window.geometry("1366x768")
main_window.title("سیستم مدیریت کارمندان پتروشیمی")
main_window.configure(bg="#00334E")

# هدر تصویری داشبورد
header_image_dashboard = PhotoImage(file=str(ASSETS_DIR / "Header_Dashboard.png"))

lbl_header = Label (main_window , image=header_image_dashboard, borderwidth=0, highlightthickness=0)
lbl_header.image = header_image_dashboard
lbl_header.place(x = 0, y = 1)

# دکمه‌های داشبورد
btn_add = Button (main_window , background="#16A34A" ,foreground="white",text="ثبت کارمند جدید"
                  ,width = 20,height = 3,font=("IRANSansWeb", 20, "bold"))
btn_add.place(x = 110, y = 550)

btn_list = Button (main_window , background="#005F73" ,foreground="white",text="لیست کارمندان"
                   ,width = 20,height = 3,font=("IRANSansWeb", 20, "bold"))
btn_list.place(x = 510, y = 550)

btn_search = Button (main_window , background="#F3F4F6" ,foreground="#005F73",text="جستجوی پیشرفته"
                     ,width = 20,height = 3,font=("IRANSansWeb", 20, "bold"))
btn_search.place(x = 910, y = 550)

# window Treeview :

def open_treeview_window()-> None:
    """باز کردن پنجره لیست کارمندان و ساخت Treeview + دکمه‌ها + جستجوی داخلی."""
    global emp_tree

    treeview_window = Toplevel(main_window)
    treeview_window.title("لیست کارمندان پتروشیمی")
    treeview_window.state("zoomed")
    w = treeview_window.winfo_screenwidth()
    h = treeview_window.winfo_screenheight()
    treeview_window.geometry(f"{w}x{h}+0+0")

    # فریم جدول + فریم دکمه‌ها
    table_frame = Frame(treeview_window)
    table_frame.pack(side="top",fill="both", expand=True)

    buttons_frame = Frame(treeview_window, bg="#F3F4F6")
    buttons_inner = Frame(buttons_frame, bg="#E0F2F5")
    buttons_inner.pack(pady=8)
    buttons_frame.pack(side="bottom", fill="x")

    # ساخت Treeview + Scrollbar
    emp_tree = ttk.Treeview(table_frame, columns=("id","personal_no","first_name","last_name","national_id"
                                              ,"department","position","employment_type","hire_date"
                                              ,"birth_date","base_salary","status","mobile_no","photo_path")
                    , show="headings",style="Custom.Treeview")
    vsb = ttk.Scrollbar(table_frame, orient="vertical", command=emp_tree.yview)
    hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=emp_tree.xview)

    emp_tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
    table_frame.rowconfigure(0, weight=1)
    table_frame.columnconfigure(0, weight=1)
    emp_tree.grid(row=0, column=0, sticky="nsew")
    vsb.grid(row=0, column=1, sticky="ns")
    hsb.grid(row=1, column=0, sticky="ew")

    # عنوان ستون‌ها
    emp_tree.heading("id", text="شناسه داخلی", anchor="center")
    emp_tree.heading("personal_no", text="شماره پرسنلی", anchor="center")
    emp_tree.heading("first_name", text="نام", anchor="center")
    emp_tree.heading("last_name", text="نام خانوادگی", anchor="center")
    emp_tree.heading("national_id", text="کد ملی", anchor="center")
    emp_tree.heading("department", text="واحد/بخش", anchor="center")
    emp_tree.heading("position", text="سمت سازمانی", anchor="center")
    emp_tree.heading("employment_type", text="نوع استخدام", anchor="center")
    emp_tree.heading("birth_date", text="تاریخ تولد", anchor="center")
    emp_tree.heading("hire_date", text="تاریخ استخدام", anchor="center")
    emp_tree.heading("base_salary", text="حقوق پایه", anchor="center")
    emp_tree.heading("status", text="وضعیت اشتغال", anchor="center")
    emp_tree.heading("mobile_no", text="شماره تلفن", anchor="center")
    emp_tree.heading("photo_path", text="عکس", anchor="center")

    # تنظیم نمایش ستون‌ها
    emp_tree.column("id", anchor="center")
    emp_tree.column("personal_no", anchor="center")
    emp_tree.column("first_name", anchor="center")
    emp_tree.column("last_name", anchor="center")
    emp_tree.column("national_id", anchor="center")
    emp_tree.column("department", anchor="center")
    emp_tree.column("position", anchor="center")
    emp_tree.column("employment_type", anchor="center")
    emp_tree.column("birth_date", anchor="center")
    emp_tree.column("hire_date", anchor="center")
    emp_tree.column("base_salary", anchor="center")
    emp_tree.column("status", anchor="center")
    emp_tree.column("mobile_no", anchor="center")
    emp_tree.column("photo_path", anchor="center")

    # رنگ‌بندی ردیف‌ها
    emp_tree.tag_configure("even", background="#E0F2F5",foreground="#00334E")
    emp_tree.tag_configure("odd", background="#B3DDE3",foreground="#00334E")

    # دکمه‌های پایین پنجره لیست کارمندان
    btn_add_emp = Button(
        buttons_inner,
        text="افزودن",
        bg="#16A34A",       # سبز تأیید (success_green)
        fg="white",
        font=("IRANSansWeb", 12, "bold"),
        width=16,
        height=2
    )

    btn_edit_emp = Button(
        buttons_inner,
        text="ویرایش",
        bg="#005F73",       # آبی صنعتی
        fg="white",
        font=("IRANSansWeb", 12, "bold"),
        width=12,
        height=2
    )

    btn_delete_emp = Button(
        buttons_inner,
        text="حذف",
        bg="#DC2626",       # قرمز خطا (error_red)
        fg="white",
        font=("IRANSansWeb", 12, "bold"),
        width=12,
        height=2
    )

    btn_refresh = Button(
        buttons_inner,
        text="به‌روزرسانی",
        bg="#F97316",       # نارنجی ایمنی (safety_orange)
        fg="white",
        font=("IRANSansWeb", 12, "bold"),
        width=14,
        height=2,command=refresh_treeview
    )

    btn_details = Button(
        buttons_inner,
        text="جزئیات",
        bg="#F3F4F6",       # پس‌زمینه روشن
        fg="#00334E",       # آبی نفتی تیره
        font=("IRANSansWeb", 12, "bold"),
        width=16,
        height=2
    )

    # وصل کردن رویداد دکمه‌ها به توابع
    btn_add_emp.config(command=on_add_emp_from_tree)
    btn_edit_emp.config(command=on_edit_emp)
    btn_delete_emp.config(command=on_delete_emp)
    btn_details.config(command=on_edit_emp)  # فعلاً جزئیات مثل ویرایش است

    # چیدمان دکمه‌ها
    btn_details.pack(side="left", padx=10)
    btn_refresh.pack(side="left", padx=10)
    btn_delete_emp.pack(side="left", padx=10)
    btn_edit_emp.pack(side="left", padx=10)
    btn_add_emp.pack(side="left", padx=10)

    # جستجو بر اساس شماره پرسنلی
    # تابع داخلی برای جستجو
    def search_by_personal_no()-> None:
        """جستجوی سریع در Treeview بر اساس شماره پرسنلی و فوکوس روی ردیف."""
        if emp_tree is None:
            return

        personal_no = ent_search_personal.get().strip()
        if not personal_no:
            messagebox.showwarning("هشدار", "لطفاً شماره پرسنلی را وارد کنید.")
            return

        found = False
        # حلقه روی همهٔ ردیف‌های Treeview
        for item in emp_tree.get_children():
            values = emp_tree.item(item, "values")
            # ستون دوم (index=1) = شماره پرسنلی
            if str(values[1]) == personal_no:
                # ردیف را در Treeview انتخاب و فوکوس کن
                emp_tree.selection_set(item)
                emp_tree.focus(item)
                emp_tree.see(item)  # اسکرول تا ردیف پیدا شده
                found = True
                break

        if not found:
            messagebox.showwarning("عدم یافتن", "کارمندی با این شماره پرسنلی پیدا نشد.")

    # لیبل، کادر و دکمه جستجو
    lbl_search = Label(
        buttons_inner,
        text="شماره پرسنلی:",
        bg="#E0F2F5",
        fg="#00334E",
        font=("IRANSansWeb", 11, "bold")
    )

    ent_search_personal = Entry(
        buttons_inner,
        font=("IRANSansWeb", 11),
        width=15,
        justify="center"
    )

    btn_search = Button(
        buttons_inner,
        text="جستجو",
        bg="#0EA5E9",
        fg="white",
        font=("IRANSansWeb", 11, "bold"),
        width=10,
        height=1,
        command=search_by_personal_no
    )

    # ویجت‌های جستجو سمت راست
    btn_search.pack(side="right", padx=8)
    ent_search_personal.pack(side="right", padx=4)
    lbl_search.pack(side="right", padx=4)

    refresh_treeview()

btn_list.config(command=open_treeview_window)

# به روز رسانی در treeview

def refresh_treeview()-> None:
    """بارگذاری مجدد داده‌ها از دیتابیس و نمایش در Treeview."""
    # اگه هنوز Treeview ساخته نشده، کاری نکن
    if emp_tree is None:
        return
    # خالی کردن همه ردیف‌های فعلی
    for row in emp_tree.get_children():
        emp_tree.delete(row)

    # گرفتن همه کارمندها از دیتابیس
    employees = manager.show_all_emps()

    # اضافه کردن رکوردها به Treeview
    for emp in employees:
        emp_tree.insert(
            "",
            "end",
            values=(
                emp.id,            # ستون اول: id
                emp.personal_no,   # ستون دوم: شماره پرسنلی
                emp.first_name,    # ستون سوم: نام
                emp.last_name,     # ستون چهارم: نام خانوادگی
                emp.national_id,       # ستون پنجم: کد ملی
                emp.department,    # ستون ششم: واحد/بخش
                emp.position,      # ستون هفتم: سمت
                emp.employment_type,      # ستون هشتم: نوع استخدام
                emp.hire_date,  # ستون نهم: تاریخ استخدام
                emp.birth_date,  # ستون دهم: تاریخ تولد
                emp.base_salary,  # ستون یازدهم: پایه حقوق
                emp.status,        # ستون دوازدهم: وضعیت اشتغال
                emp.mobile_no,         # ستون سیزدهم: شماره موبایل
                emp.photo_path        # ستون چهاردهم: عکس


            )
        )
    tag_rows()

def tag_rows()-> None:
    """اعمال تگ‌های even/odd برای رنگ‌بندی ردیف‌های Treeview."""
    # اگر هنوز Treeview نداریم، کاری نکن
    if emp_tree is None:
        return
    # تگ‌گذاری زوج و فرد
    for index, item in enumerate(emp_tree.get_children()):
        if index % 2 == 0:
            emp_tree.item(item, tags=("even",))
        else:
            emp_tree.item(item, tags=("odd",))

def on_edit_emp()-> None:
    """باز کردن فرم ثبت/ویرایش در حالت ویرایش برای ردیف انتخاب‌شده"""
    if emp_tree is None:
        return

    selected = emp_tree.selection()
    if not selected:
        messagebox.showwarning("هشدار", "لطفاً یک کارمند را از لیست انتخاب کنید.")
        return

    item_id = selected[0]           # شناسهٔ ردیف انتخاب‌شده در Treeview
    values = emp_tree.item(item_id, "values")

    # ستون اول (index 0) = id در دیتابیس
    db_id = values[0]

    try:
        db_id = int(db_id)
    except ValueError:
        messagebox.showerror("خطا", "شناسهٔ داخلی رکورد نامعتبر است.")
        return

    # واکشی شیء Employee از دیتابیس
    emp = manager.get_emp_by_id(db_id)
    if emp is None:
        messagebox.showerror("خطا", "رکورد کارمند در دیتابیس پیدا نشد.")
        return

    # باز کردن فرم ثبت/ویرایش در حالت ویرایش
    open_add_edit_window("edit", emp_data=emp)
    # بعد از بستن فرم، کاربر می‌تواند با «به‌روزرسانی» لیست را رفرش کند.

def on_add_emp_from_tree()-> None:
    """باز کردن فرم ثبت کارمند جدید از داخل پنجرهٔ لیست کارمندان"""
    open_add_edit_window("add")

def on_delete_emp()-> None:
    """حذف کارمند انتخاب‌شده از Treeview و دیتابیس"""
    if emp_tree is None:
        return

    selected = emp_tree.selection()
    if not selected:
        messagebox.showwarning("هشدار", "لطفاً یک کارمند را از لیست انتخاب کنید.")
        return

    item_id = selected[0]
    values = emp_tree.item(item_id, "values")

    db_id = values[0]  # ستون اول = id
    personal_no = values[1]  # برای نمایش در پیام تأیید (اختیاری)

    try:
        db_id = int(db_id)
    except ValueError:
        messagebox.showerror("خطا", "شناسهٔ داخلی رکورد نامعتبر است.")
        return

    # تأیید کاربر برای حذف
    confirm = messagebox.askyesno(
        "تأیید حذف",
        f"آیا از حذف این کارمند با شماره پرسنلی {personal_no} مطمئن هستید؟"
    )
    if not confirm:
        return

    ok = manager.delete_emp(db_id)
    if ok:
        messagebox.showinfo("موفقیت", "کارمند با موفقیت حذف شد.")
        refresh_treeview()
    else:
        messagebox.showerror("خطا", "در حذف کارمند خطایی رخ داد.")


# Add/Edit Window
def open_add_edit_window(mode:str="add", emp_data=None)-> None:
    """باز کردن فرم ثبت/ویرایش کارمند (mode='add' یا mode='edit')."""
    add_edit_window = Toplevel(main_window)
    add_edit_window.resizable(False, False)
    add_edit_window.update_idletasks()
    screen_width = add_edit_window.winfo_screenwidth()
    screen_height = add_edit_window.winfo_screenheight()
    window_width = 1366
    window_height = 768
    x = (screen_width // 2) - (window_width // 2)
    y = (screen_height // 2) - (window_height // 2)
    add_edit_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
    add_edit_window.geometry("1366x768")
    add_edit_window.title("ثبت/ویرایش کارمند")
    add_edit_window.configure(bg="#F3F4F6")

    # شماره پرسنلی
    lbl_personal_no = Label(
        add_edit_window,
        text="شماره پرسنلی",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_personal_no.place(x = 1200, y = 30)
    txt_personal_no = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_personal_no.place(x=900, y=30)

    # نام
    lbl_first_name = Label(
        add_edit_window,
        text="نام",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_first_name.place(x = 1200, y = 130)
    txt_first_name = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_first_name.place(x=900, y=130)

    # نام خانوادگی
    lbl_last_name = Label(
        add_edit_window,
        text="نام خانوادگی",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_last_name.place(x = 1200, y = 230)
    txt_last_name = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_last_name.place(x=900, y=230)

    # کد ملی
    lbl_national_id = Label(
        add_edit_window,
        text="کد ملی",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_national_id.place(x = 1200, y = 330)
    txt_national_id = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_national_id.place(x=900, y=330)

    # واحد/بخش
    lbl_department = Label(
        add_edit_window,
        text="واحد/بخش",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_department.place(x = 1200, y = 430)
    cmb_department = ttk.Combobox(
        add_edit_window,
        font=("IRANSansWeb", 16),
        justify="center",
        state="readonly",
        values=[
            "بهره برداری",
            "تعمیرات",
            "مالی/اداری",
            "کنترل کیفیت",
            "انبار",
            "HSE",
            ]
    )
    cmb_department.place(x=900, y=430, width=250)

    # سمت سازمانی
    lbl_position = Label(
        add_edit_window,
        text="سمت سازمانی",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_position.place(x = 1200, y = 530)
    txt_position = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_position.place(x=900, y=530)

    # نوع استخدام
    lbl_employment_type = Label(
        add_edit_window,
        text="نوع استخدام",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_employment_type.place(x = 700, y = 30)
    cmb_employment_type = ttk.Combobox(
        add_edit_window,
        font=("IRANSansWeb", 16),
        justify="center",
        state="readonly",
        values=[
            "رسمی",
            "قراردادی",
            "پیمانکار",
            ]
    )
    cmb_employment_type.place(x=400, y=30, width=250)

    # تاریخ استخدام
    lbl_hire_date = Label(
        add_edit_window,
        text="تاریخ استخدام",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_hire_date.place(x =700, y = 130)
    txt_hire_date = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_hire_date.place(x=400, y=130)

    # تاریخ تولد
    lbl_birth_date = Label(
        add_edit_window,
        text="تاریخ تولد",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_birth_date.place(x = 700, y = 230)
    txt_birth_date = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_birth_date.place(x=400, y=230)

    # پایه حقوق
    lbl_base_salary = Label(
        add_edit_window,
        text="پایه حقوق",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_base_salary.place(x = 700, y = 330)
    txt_base_salary = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_base_salary.place(x=400, y=330)

    # وضعیت اشتغال
    lbl_status = Label(
        add_edit_window,
        text="وضعیت اشتغال",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_status.place(x = 700, y = 430)
    cmb_status = ttk.Combobox(
        add_edit_window,
        font=("IRANSansWeb", 16),
        justify="center",
        state="readonly",
        values=[
            "شاغل",
            "مرخصی",
            "ماموریت","بازنشسته","قطع همکاری",
            ]
    )
    cmb_status.place(x=400, y=430, width=250)

    # شماره موبایل
    lbl_mobile_no = Label(
        add_edit_window,
        text="شماره تلفن",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        bg="#F3F4F6",                      # پس‌زمینه
        )
    lbl_mobile_no.place(x = 700, y = 530)
    txt_mobile_no = Entry(
        add_edit_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_mobile_no.place(x=400, y=530)

    # عکس

    txt_photo_path = Entry(
        add_edit_window,
        font=("IRANSansWeb", 12),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center",width=20
    )
    txt_photo_path.place(x=100, y=390)

    #  لیبل پیش ‌نمایش تصویر
    lbl_photo_preview = Label(
        add_edit_window,
        bg="#F3F4F6",
        borderwidth=1,
        relief="solid",
        )
    lbl_photo_preview.place(x=50, y=80,width=300, height=300)

    def update_photo_preview(file_path:str)-> None:
        """بارگذاری و نمایش پیش‌نمایش تصویر انتخاب‌شده"""
        try:
            img = Image.open(file_path)

            # کوچک ‌کردن تصویر برای پیش‌ نمایش
            img.thumbnail((500, 500))

            photo_img = ImageTk.PhotoImage(img)

            # نمایش در لیبل
            lbl_photo_preview.config(image=photo_img)

            # جلوگیری از حذف ‌شدن عکس توسط garbage collector
            lbl_photo_preview.image = photo_img

        except Exception as e:
            messagebox.showerror("خطا در بارگذاری تصویر", f"امکان نمایش تصویر وجود ندارد.\n{e}")

    def select_photo()-> None:
        """انتخاب عکس از سیستم و نمایش پیش‌نمایش + ثبت مسیر در Entry."""
        file_path = filedialog.askopenfilename(
            parent=add_edit_window,
            title="انتخاب عکس کارمند",
            filetypes=[
                ("تصاویر", "*.png;*.jpg;*.jpeg;*.bmp"),
                ("PNG", "*.png"),
                ("JPEG", "*.jpg;*.jpeg"),
                ("همه فایل‌ها", "*.*"),
            ]
        )
        if file_path:
            txt_photo_path.delete(0, END)
            txt_photo_path.insert(0, file_path)
            update_photo_preview(file_path)

    # دکمه انتخاب عکس
    btn_select_photo = Button(
        add_edit_window,
        text="انتخاب عکس",
        bg="#005F73",
        fg="white",
        font=("IRANSansWeb", 12, "bold"),
        command=select_photo
    )
    btn_select_photo.place(x=140, y=430)

    # حالت ویرایش
    if mode == "edit" and emp_data is not None:

        # شماره پرسنلی ...
        txt_personal_no.insert(0, str(emp_data.personal_no))
        txt_personal_no.config(state="disabled")

        # نام و نام خانوادگی
        txt_first_name.insert(0, emp_data.first_name or "")
        txt_last_name.insert(0, emp_data.last_name or "")

        # کد ملی
        txt_national_id.insert(0, emp_data.national_id or "")

        # واحد/بخش
        cmb_department.set(emp_data.department or "")

        # سمت سازمانی
        txt_position.insert(0, emp_data.position or "")

        # نوع استخدام
        cmb_employment_type.set(emp_data.employment_type or "")

        # تاریخ استخدام و تولد
        txt_hire_date.insert(0, emp_data.hire_date or "")
        txt_birth_date.insert(0, emp_data.birth_date or "")

        # پایه حقوق
        if emp_data.base_salary is not None:
            base_salary_value = str(emp_data.base_salary)
        else:
            base_salary_value = ""

        txt_base_salary.insert(0, base_salary_value)

        # وضعیت اشتغال
        cmb_status.set(emp_data.status or "")

        # شماره موبایل
        txt_mobile_no.insert(0, emp_data.mobile_no or "")

        # مسیر عکس + پیش‌نمایش
        if emp_data.photo_path:
            txt_photo_path.insert(0, emp_data.photo_path)
            update_photo_preview(emp_data.photo_path)

    def save_employee()-> None:
        """ذخیره اطلاعات فرم (Add یا Edit) و بستن پنجره در صورت موفقیت."""
        personal_no = txt_personal_no.get()
        first_name = txt_first_name.get()
        last_name = txt_last_name.get()
        national_id = txt_national_id.get()
        department = cmb_department.get()
        position = txt_position.get()
        employment_type = cmb_employment_type.get()
        birth_date = txt_birth_date.get()
        hire_date = txt_hire_date.get()
        base_salary = txt_base_salary.get()
        status = cmb_status.get()
        mobile_no = txt_mobile_no.get()
        photo_path = txt_photo_path.get()

        # تشخیص این‌که الان در حالت ثبت هستیم یا ویرایش
        if mode == "add":
            # حالت ثبت کارمند جدید
            ok = manager.add_emp(
                personal_no, first_name, last_name, national_id, department, position,
                employment_type, birth_date, hire_date, base_salary, status,
                mobile_no, photo_path
            )

        elif mode == "edit" and emp_data is not None:

            # حالت ویرایش کارمند موجود
            key_ = emp_data.id  # کلید اصلی رکورد در جدول (ستون id)
            ok = manager.update_emp(
                key_,
                first_name, last_name, national_id, department, position,
                employment_type, birth_date, hire_date, base_salary, status,
                mobile_no, photo_path
            )

        # نتیجه نهایی
        if ok:
            print("✔ اطلاعات با موفقیت ذخیره شد")
            add_edit_window.destroy()
        else:
            print("❌ خطا در ذخیره اطلاعات")

    # دکمه ذخیره
    btn_save_open_add_edit_window = Button (add_edit_window , background="#16A34A" ,foreground="white",text="ذخیره"
                      ,width = 15,height = 1,font=("IRANSansWeb", 14, "bold"),command=save_employee)
    btn_save_open_add_edit_window.place(x = 510, y = 650)

    # دکمه انصراف
    btn_cancel_open_add_edit_window = Button (add_edit_window , background="#DC2626" ,foreground="white",text="انصراف"
                      ,width = 15,height = 1,font=("IRANSansWeb", 14, "bold"),command=add_edit_window.destroy)
    btn_cancel_open_add_edit_window.place(x = 810, y = 650)

btn_add.config(command=lambda: open_add_edit_window("add"))

# پنجره جستجوی پیشرفته
def open_search_window()-> None:
    """باز کردن پنجره جستجوی پیشرفته بر اساس شماره پرسنلی."""
    search_window = Toplevel(main_window)
    search_window.resizable(False, False)
    search_window.update_idletasks()
    screen_width = search_window.winfo_screenwidth()
    screen_height = search_window.winfo_screenheight()
    window_width = 1366
    window_height = 768
    x = (screen_width // 2) - (window_width // 2)
    y = (screen_height // 2) - (window_height // 2)
    search_window.geometry(f"{window_width}x{window_height}+{x}+{y}")
    search_window.geometry("1366x768")
    search_window.title("جستجوی کارمندان")
    search_window.configure(bg="#00334E")

    header_image_search_window = PhotoImage(file=str(ASSETS_DIR / "search_window.png"))

    lbl_header_search_window = Label (search_window , image=header_image_search_window, borderwidth=0,
                                      highlightthickness=0)
    lbl_header_search_window.image = header_image_search_window
    lbl_header_search_window.place(x = 0, y = 1)

    # شماره پرسنلی

    lbl_personal_no_search_window = Label(
        search_window,
        text="شماره پرسنلی",
        font=("IRANSansWeb", 16, "bold"),
        fg="#00334E",                     # رنگ متن
        )
    lbl_personal_no_search_window.place(x = 1200, y = 300)
    txt_personal_no_search_window = Entry(
        search_window,
        font=("IRANSansWeb", 18),
        fg="#00334E",
        bg="#FFFFFF",
        highlightthickness=2,
        highlightbackground="#005F73",
        relief="solid",
        borderwidth=1,justify="center"
    )
    txt_personal_no_search_window.place(x=900, y=300)

    btn_search_window_ok = Button (search_window , background="#16A34A" ,foreground="white",text="جستجو"
                      ,width = 15,height = 1,font=("IRANSansWeb", 14, "bold"))
    btn_search_window_ok.place(x = 1100, y = 450)

    btn_search_window_cancel = Button (search_window , background="#DC2626" ,foreground="white",text="انصراف"
                       ,width = 15,height = 1,font=("IRANSansWeb", 14, "bold"))
    btn_search_window_cancel.place(x = 900, y = 450)

    #  دستورات دکمه جستجوی پیشرفته پنجره داشبورد
    def do_advanced_search()-> None:
        """جستجو بر اساس شماره پرسنلی در دیتابیس و باز کردن فرم در حالت ویرایش"""
        personal_no = txt_personal_no_search_window.get().strip()
        if not personal_no:
            messagebox.showwarning("هشدار", "لطفاً شماره پرسنلی را وارد کنید.")
            return

        # جستجو در دیتابیس بر اساس شماره پرسنلی
        emp = manager.get_emp_by_personal_no(personal_no)
        if emp is None:
            messagebox.showwarning("عدم یافتن", "کارمندی با این شماره پرسنلی پیدا نشد.")
            return

        # اگر پیدا شد باز کردن فرم ثبت/ویرایش در حالت ویرایش
        open_add_edit_window("edit", emp_data=emp)

    def cancel_advanced_search()-> None:
        """بستن پنجره جستجوی پیشرفته"""
        search_window.destroy()

    # وصل کردن توابع به دکمه‌ها
    btn_search_window_ok.config(command=do_advanced_search)
    btn_search_window_cancel.config(command=cancel_advanced_search)

# اتصال دکمه جستجوی پیشرفته داشبورد به پنجره جستجوی پیشرفته
btn_search.config(command=open_search_window)

main_window.mainloop()