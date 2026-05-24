"""def check_day(year,month):
    day=30
    if year%4==0:
        if year%100!=0 and year%400==0:
            if month==2:
                days=day-1
                print(days)
    elif month==2:
        days=day-2
        print(days)

    elif month<8:
        if month%2!=0:
            days=day+1
            print(days)
        else:
            print(day)
    elif month>=8:
        if month%2==0:
            days=day+1
            print(days)
        else:
            print(day)
    
    
year=int(input("Enter the year:"))
month=int(input("Enter the month in number:"))
check_day( year,month)"""
   

def leap_year(year):
   if year%4==0:
       if year%100==0:
           if year%400==0:
               return True
           else:
               return False
       else:
           return False
   else:
       return False
    
    

def days_in_month(year,name):
    days_list=[31,28,31,30,31,30,31,31,30,31,30,31]
    if leap_year(year) and month ==2:
        return 29
    else:
        return days_list[month-1]

year=int(input("Enter a year:"))
month=int(input("Enter a month:"))
days=days_in_month(year,month)
print(days)