import requests
import json

class Team:
    # ... (کلاس تو بی‌نقص بود، نیازی به تغییر نیست)
    def __init__(self, raw_data):
        self.id = raw_data.get('team_id')
        self.name = raw_data.get('name', 'Unknown Team')
        self.wins = raw_data.get('wins', 0)
        self.losses = raw_data.get('losses', 0)

    def display_record(self):
        print(f"Team {self.name} -- Record: {self.wins} Wins / {self.losses} Losses")

    def calculate_winrate(self):
        total_games = self.wins + self.losses
        if total_games <= 0:
            return 0
        else:
            return (self.wins / total_games) * 100

all_teams = []
URL = "https://api.opendota.com/api/teams"

try:
    print("Connecting to OpenDota API...")
    raw_team_data = requests.get(URL).json()
    print(f"Found data for {len(raw_team_data)} teams.")

    for data in raw_team_data:
        new_team = Team(data)
        all_teams.append(new_team)

    best_team_name = ""
    best_rate = 0

    print("\n--- Team Records ---")

    # NEW: باز کردن فایل برای نوشتن
    # 'w' یعنی حالت "Write" (بازنویسی کامل)
    # encoding="utf-8" برای پشتیبانی از نام‌های غیراینگلیسی است
    with open("team_report.txt", "w", encoding="utf-8") as f:
        
        f.write("--- Team Records ---\n") # NEW: نوشتن تیتر در فایل

        for team in all_teams:
            # ۱. چاپ در کنسول (مثل قبل)
            team.display_record()
            
            # NEW: ۲. ساختن همان رشته برای فایل
            record_string = f"Team {team.name} -- Record: {team.wins} Wins / {team.losses} Losses\n"
            # NEW: ۳. نوشتن رشته در فایل (همراه با \n برای رفتن به خط بعد)
            f.write(record_string)

            current_rate = team.calculate_winrate()
            if current_rate > best_rate:
                best_rate = current_rate
                best_team_name = team.name

        # NEW: نوشتن خلاصه نهایی در فایل
        f.write("\n" + "=" * 30 + "\n")
        f.write(f"*** Best Team: {best_team_name} ***\n")
        f.write(f"   Win Rate: {best_rate:.2f}%\n")

    # چاپ نهایی در کنسول (مثل قبل)
    print("\n" + "=" * 30)
    print(f"*** Best Team: {best_team_name} ***")
    print(f"   Win Rate: {best_rate:.2f}%")
    
    # NEW: پیام موفقیت‌آمیز بودن ذخیره فایل
    print(f"\nSuccessfully saved report to 'team_report.txt'!")

except requests.exceptions.RequestException as e:
    print(f"Error connecting to API: {e}")
except IOError as e:
    # NEW: مدیریت خطاهای احتمالی مربوط به "نوشتن فایل"
    print(f"Error writing to file: {e}")