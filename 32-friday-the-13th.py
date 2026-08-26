import datetime
def friday_the_13th():
    debug=False
    #start_date=datetime.date(2025,6,14)
    start_date=datetime.date.today()
    if (debug):
        print("today is: %s" %(start_date))
        print("day of week %i" %(start_date.isoweekday()))

    days_to_friday=5-start_date.isoweekday()
    if (days_to_friday<0):
        days_to_friday=7+days_to_friday
    if (debug):
        print("days_to_friday: %s" %(days_to_friday))
    firday=start_date+datetime.timedelta(days=days_to_friday)
    if (debug):
        print(start_date+datetime.timedelta(days=days_to_friday))
    if (debug):        
        print(firday.isoweekday())
    while (firday.day != 13 ):
        firday+=datetime.timedelta(days=7)
    if (debug):        
        print("1st friday 13th is %s" %(str(firday)))
        print("1st friday 13th is %s" %(str(firday.isoweekday())))
    return(str(firday))