def dictionary_loop_exercise():
    vocabulary = {
        "book": "کتاب",
        "car": "ماشین",
        "sun": "خورشید"
    }

    print("--- لغت‌نامه کوچک من ---")

    # یک حلقه for با استفاده از .items() روی دیکشنری vocabulary بنویس
    # برای کلید از نام word و برای مقدار از نام meaning استفاده کن
    for word, meaning in vocabulary.items():
        # در اینجا با استفاده از f-string، جمله مورد نظر را چاپ کن
        # کد شما در اینجا
        print (f"en:{word}==fa:{meaning}")


# اجرای تابع تمرین
dictionary_loop_exercise()