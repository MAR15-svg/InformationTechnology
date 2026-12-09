def is_prime(n):
    if n <= 0:
        return false
    for i in range(2, n):
        if n % i == 0:
            return False
    return True
print(is_prime (7))
print(is_prime (10))
print(is_prime (11))