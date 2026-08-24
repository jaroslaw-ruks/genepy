import string

for a in string.ascii_lowercase:
    for b in string.ascii_lowercase:
        if a != b:
            print("%s%s" %(a,b))