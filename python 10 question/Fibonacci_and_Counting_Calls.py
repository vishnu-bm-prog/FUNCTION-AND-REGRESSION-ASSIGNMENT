count = 0
def fib(n):
    global count
    count = count + 1
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n-1) + fib(n-2)
numbers = []
for i in range(8):
    numbers.append(fib(i))
print(numbers)
count = 0
print("fib(4) =", fib(4), "using", count, "calls")