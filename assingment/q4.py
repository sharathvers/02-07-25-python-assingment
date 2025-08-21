def factorial_number(a):
    factorial = 1
    for i in range(1, a+1):
        factorial*=i
    print(factorial)
factorial_number(5)
