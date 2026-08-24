for number in range(0,1001,1):
    if number%7==0:
        sum=0
        n=int(number/7)
        for digit in str(n):
            sum+=int(digit)
        if sum%3==0:
            print(number)