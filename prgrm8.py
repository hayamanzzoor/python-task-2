calls = 0

def fib(n):
    global calls
    calls += 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

fib_list = [fib(i) for i in range(8)]
print(fib_list)

calls = 0
ans = fib(4)
print(f"fib(4) = {ans} using {calls} calls")