def dictionary_exercise():
    # ۱. دیکشنری ماشین را اینجا بسازید
    my_car = {
        # کلید و مقدارهای خواسته شده را اینجا وارد کنید
        "brand" :"Toyota",
        "model ":"Camry",
        "year"  : 2020
    }
    
    # ۲. مدل ماشین را چاپ کنید
    print(f"model :{my_car["model"]}")
    # کد شما در اینجا
    
    # ۳. سال ماشین را تغییر دهید
    # کد شما در اینجا
    my_car["year"]=2023
    # ۴. رنگ ماشین را اضافه کنید
    # کد شما در 'اینجا
    my_car["color"]="blue"
    # ۵. دیکشنری نهایی را چاپ کنید
    print("اطلاعات نهایی ماشین:")
    print(my_car)


# اجرای تابع تمرین
dictionary_exercise()