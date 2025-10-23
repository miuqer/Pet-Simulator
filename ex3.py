def find_even_numbers():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    print("اعداد زوج در لیست:")

    # یک حلقه for بنویس که روی لیست numbers حرکت کند
    # اسم متغیر موقت را number بگذار
    for number in numbers:
        # داخل حلقه، یک شرط if برای چک کردن زوج بودن number بنویس
        # اگر شرط درست بود، number را چاپ کن
        # کد خود را اینجا بنویسید
        if number%2==0:
            print(f"{number} = even")


# اجرای تابع تمرین
find_even_numbers()