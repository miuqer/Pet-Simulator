def collect_even_numbers():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    
    # ۱. یک لیست خالی برای نگهداری اعداد زوج
    even_numbers = []

    # ۲. یک حلقه for برای حرکت روی لیست numbers
    for number in numbers:
        # ۳. با یک شرط if، زوج بودن عدد را چک کن
        # ۴. اگر زوج بود، آن را به لیست even_numbers اضافه کن (append)
        # کد خود را اینجا بنویسید
        if number%2==0:
            even_numbers.append(number)

    # ۵. در انتها و بیرون از حلقه، لیست نهایی را چاپ کن
    print("لیست نهایی اعداد زوج:")
    print(even_numbers)


# اجرای تابع تمرین
collect_even_numbers()