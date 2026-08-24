import math
import itertools
def is_prime(n):
    prime=True
    if n == 1:
        return False
    for i in range(2,int(math.sqrt(n)+1),1):
        if (n%i==0 and n!=i):
            return False
        elif (n%i==0 and n==i):
            return True
    return True

for i in itertools.count(100_000_000,1):
    if is_prime(i):
        print(i)
        break