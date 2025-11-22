

# число фибоначи
def fibon(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for i in range(2, n + 1):
        a, b = b, a + b
    return b
print(fibon(4))


# Простой калькулятор
def calculator(a, b, operation):
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    elif operation == '/':
        return a / b if b != 0 else "Ошибка: деление на ноль"
    else:
        return "Неизвестная операция"

print(calculator(10, 5, '+'))
print(calculator(10, 5, '-'))
print(calculator(10, 5, '*'))
print(calculator(10, 5, '/'))


# Факториал
def factorial(n):
    f=1
    for i in range(1,n+1):
        f*=i
    return f

print(factorial(5))


# Среднее арифметическое
def average(numbers):
    s=0
    for num in numbers:
        s+=num
    return s/len(numbers) if len(numbers)>0 else 0

print(average([1, 2, 3, 4, 5]))

# палиндром
def is_palindrome(s):
    s = s.lower()
    return s == s[::-1]

print(is_palindrome("Madam"))