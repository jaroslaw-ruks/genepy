import math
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

def sum_primes(n):
    prime_sum=0
    for i in range(1,n,1):
        if is_prime(i):
            prime_sum+=i
    return prime_sum