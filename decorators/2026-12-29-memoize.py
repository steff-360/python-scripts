# Decorator: memoizar resultados de funciones puras
import functools

def memoize(fn):
    cache = {}
    @functools.wraps(fn)
    def wrapper(*args):
        if args not in cache:
            cache[args] = fn(*args)
        return cache[args]
    return wrapper

@memoize
def fib(n):
    if n <= 1: return n
    return fib(n - 1) + fib(n - 2)

print([fib(i) for i in range(10)])  # [0,1,1,2,3,5,8,13,21,34]
