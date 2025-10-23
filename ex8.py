def safe_divide():
    try:
        numerator_str = input("عدد اول (صورت کسر) را وارد کنید: ")
        denominator_str = input("عدد دوم (مخرج کسر) را وارد کنید: ")
        
        numerator = float(numerator_str)
        denominator = float(denominator_str)
        
        result = numerator / denominator
        
        print(f"نتیجه تقسیم: {result}")

    except ValueError:
        # پیغام واضح‌تر برای کاربر
        print("خطا! لطفاً فقط عدد وارد کنید.")
        
    except ZeroDivisionError:
        # پیغام واضح‌تر برای کاربر
        print("خطا! تقسیم بر صفر ممکن نیست.")

# اجرای تابع تمرین
safe_divide()