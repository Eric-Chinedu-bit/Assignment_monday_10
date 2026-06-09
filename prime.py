#This input allos the user to set a limit on the search for prime number
n = int(input("Enter a number: "))

#this test every number from 2 until the nth term, look for prime numbers. "is_prime = true" makes every number a prime until they are tested and proven otherwise.
for x in range(2, n + 1):
    is_prime = True

#
    for y in range(2, x):
        if x % y == 0:
            is_prime = False
            break

#    
    if is_prime:
        print(x, end = " ")