#intro UI
print ("Sina's prime number sieve! \nplease enter the cap/limit for the sieve...")
n_limit = int (input ()) +1

#booleans!
is_prime = [True] *n_limit
is_prime[0] = False
is_prime[1]  = False

#the outer loop
for current_num in range (2, n_limit):
    if is_prime[current_num] == False:
        continue
    elif is_prime[current_num] == True:
        for i in range (current_num * current_num, n_limit , current_num):
            is_prime[i] = False
# print the list of prime numbers
print("\nPrime numbers up to", n_limit - 1, ":")
for number in range(n_limit):
    if is_prime[number]:
        print(number, end="-")