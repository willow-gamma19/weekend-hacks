def fib(n, _m={0: 0, 1: 1}):
    if n not in _m:
        _m[n] = fib(n - 1) + fib(n - 2)
    return _m[n]

if __name__ == '__main__':
    print([fib(i) for i in range(10)])
