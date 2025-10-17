import datetime
def get_days_from_today():
    while True:
        giv_day=input("enter your date in format of yyyy/mm/dd :")
        try:
            current_time=datetime.date.today()
            given_day=datetime.datetime.strptime(giv_day, "%Y/%m/%d").date()
            break
        except ValueError:
            print("incorrect data. Please print the date in format of yyyy/mm/dd")
    
    result_date=current_time-given_day
    return result_date.days

print (get_days_from_today())
