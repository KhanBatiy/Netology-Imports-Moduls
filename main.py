from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime, timedelta, timezone, date

today = date.today()
dt = datetime.now()
tz = timezone(timedelta(hours=3))
moscow_time = datetime.now(tz)


if __name__ == "__main__":
    print("moscow_time -", moscow_time)
    print(dt.strftime("%Y-%m-%d %H:%M:%S"))
    print(dt.strftime("%A, %d %B %Y"))
    calculate_salary()
    get_employees()
    print(f"VSJO! - {today}")
