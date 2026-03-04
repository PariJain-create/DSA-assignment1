class Stack:
    def __init__(self):
        self.data = []

    def push(self, x):
        self.data.append(x)

    def pop(self):
        if self.is_empty():
            return None
        return self.data.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.data[-1]

    def is_empty(self):
        return len(self.data) == 0

    def size(self):
        return len(self.data)


def reverse_string(s):
    stack = Stack()
    for ch in s:
        stack.push(ch)

    result = ""
    while not stack.is_empty():
        result += stack.pop()

    return result


def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


count1 = 0
def fib1(n):
    global count1
    count1 += 1
    if n <= 1:
        return n
    return fib1(n - 1) + fib1(n - 2)


count2 = 0
def fib2(n, memo=None):
    global count2
    count2 += 1

    if memo is None:
        memo = {}

    if n in memo:
        return memo[n]

    if n <= 1:
        memo[n] = n
    else:
        memo[n] = fib2(n - 1, memo) + fib2(n - 2, memo)

    return memo[n]