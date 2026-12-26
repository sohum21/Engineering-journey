n = int(input("Enter a positive integer: "))
original = n
reversed_num = 0

if n < 0:
    print(f"{n} is not a palindrome.")
else:
    while n > 0:
        remainder = n % 10
        reversed_num = reversed_num * 10 + remainder
        n //= 10 

    if original == reversed_num:
        print(f"{original} is a palindrome.")
    else:
        print(f"{original} is not a palindrome.")
