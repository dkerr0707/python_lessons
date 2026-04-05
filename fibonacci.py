def fib_fast(n):
    if n < 2:
        return n

    n_minus_1 = 1
    n_minus_2 = 0

    for i in range(2, n+1):
        swp = n_minus_1
        n_minus_1 = n_minus_1 + n_minus_2
        n_minus_2 = swp

    return n_minus_1

def fib_rec(n):
    if n < 2:
        return n

    return fib_rec(n-1) + fib_rec(n-2)


def fib(n):
    seq = [0, 1]
    if n < 2:
        return seq[n]

    for i in range(2, n+1):
        seq.append(seq[i-1] + seq[i-2])
        
    return seq[-1]

print(fib(0))
print(fib(1))
print(fib_fast(6))
print(fib_fast(10))
print(fib_fast(40))
print(fib_rec(40))
