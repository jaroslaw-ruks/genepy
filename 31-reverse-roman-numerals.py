def from_roman_numeral(roman_numeral):
    debug=False
    translator= {
    "I":1,
    "V":5,
    "X":10,
    "L":50,
    "C":100,
    "D":500,
    "M":1000
    }
    #print(list(roman_numeral)[0])
    #print(translator[list(roman_numeral)[0]])
    #result=translator[list(roman_numeral)[0]]
    result=0
    if ( debug ):
        print("start %s" %(result))
    for idx, x in  enumerate(list(roman_numeral)[:-1]):
        current_digit=translator[roman_numeral[idx]]
        next_digit=translator[roman_numeral[idx+1]]
        if (debug):
            print("idx: %s, current: %s, next: %s, " %( idx, current_digit,next_digit))
        if current_digit >= next_digit :
            if(debug):
                print("+",current_digit)
            result+=current_digit
            if(debug):
                print(result)
        else:
            if(debug):
                print("-",current_digit)
                print("value:",translator[x])
            result-=current_digit
            if(debug):
                print(result)
    last_digit=list(roman_numeral[-1])
    if(debug):
        print("LAST: %s" %(str(list(roman_numeral[-1])[0])))
        print("last digit: %s" %(translator[last_digit[0]]))
    result+=translator[str(list(roman_numeral[-1])[0])]
    # print(result)
    return(result)

print(from_roman_numeral("MM"))