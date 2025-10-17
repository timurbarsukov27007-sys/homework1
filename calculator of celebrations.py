import datetime
def get_upcoming_birthdays():
    users = [
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.02.27"},
    {"name": "James Dean", "birthday": "1985.04.17"},
    {"name": "Elvis Dean", "birthday": "1986.09.27"}
]
    now = datetime.datetime.now().date()
    upcoming=[]
    for u in users:
        birthday=datetime.datetime.strptime(u["birthday"], "%Y.%m.%d").date()
        next_birthday=birthday.replace(year=now.year)
        celebration=next_birthday
        if next_birthday<now:
            celebration = next_birthday.replace(year=now.year + 1)
        else:
            celebration= next_birthday
        if celebration.weekday() == 5:
            celebration += datetime.timedelta(days=2)
        elif celebration.weekday() == 6:
            celebration += datetime.timedelta(days=1)
        upcoming.append({"name": u["name"], "celebration_date": celebration})
    return upcoming