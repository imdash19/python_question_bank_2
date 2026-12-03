# Write a function that takes a range (start and end) and returns a list of all prime numbers within that range. Optimize the check by only testing divisors up to the square root of the number.

import math

def find_primes(start, end):
    primes = []

    for num in range(max(2, start), end + 1):
        is_prime = True

        for i in range(2, math.isqrt(num) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            primes.append(num)

    return primes


start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

if start > end:
    print("Invalid range.")
else:
    result = find_primes(start, end)
    print("Prime numbers:", result)
