from datetime import date


def calculate_age(dob_str):
    # using the '-' as the separator as suggested in the coda file
    day, month, year = map(int, dob_str.split('-'))
    dob = date(year, month, day)
    today = date.today()
    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        month -= 1
        prev_month = date(today.year, today.month -
                          1 if today.month > 1 else 12, 1)
        days_in_prev_month = (today.replace(
            day=1) - prev_month.replace(day=1)).days
        days += days_in_prev_month

    if months < 0:
        years -= 1
        months += 12

    print(f"Age: {years} years, {months} months, and {days} days")


dob_input = input("Enter your date of birth (dd-mm-yyyy): ")
calculate_age(dob_input)
