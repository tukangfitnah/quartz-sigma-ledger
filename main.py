"""Quartz Sigma Ledger: exact divisor sums for up to 128 integers below 2^62.

Strategy, fastest first: strip tiny prime factors with one C-level gcd
against a primorial, settle primality with a deterministic Miller-Rabin
base set that is exact below 2^64, and split whatever composite remains
with Brent's variant of Pollard rho using batched gcds.  Sigma is then
assembled multiplicatively from the prime exponents.
"""
from math import gcd
import os

# Primes up to 100, used both for the primorial screen and exponent counts.
SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59,
         61, 67, 71, 73, 79, 83, 89, 97)
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p

# Deterministic Miller-Rabin witnesses, exact for every n < 2^64.
WITNESSES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Exact primality for n < 2^64 (n odd, no factor <= 97 assumed)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in WITNESSES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho_split(n):
    """Return a nontrivial divisor of composite odd n (Brent + batch gcd)."""
    c = 1
    while True:
        y = 2
        r = 1
        q = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                step = r - k
                if step > 128:
                    step = 128
                for _ in range(step):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += step
            r <<= 1
        if g == n:
            # Batch overshot: replay the last block one step at a time.
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
            if g == n:
                c += 1
                continue
        return g


def collect(n, bag):
    """Append the prime factors of n (with multiplicity) to bag."""
    if n == 1:
        return
    if is_prime(n):
        bag.append(n)
        return
    d = rho_split(n)
    collect(d, bag)
    collect(n // d, bag)


def sigma(x):
    """Sum of all positive divisors of x, for 1 <= x < 2^62."""
    if x == 1:
        return 1
    total = 1
    rest = x
    # One gcd reveals every small factor present; divide those out fully.
    common = gcd(rest, PRIMORIAL)
    if common > 1:
        for p in SMALL:
            if common % p == 0:
                term = 1
                power = 1
                while rest % p == 0:
                    rest //= p
                    power *= p
                    term += power
                total *= term
                if rest == 1:
                    return total
    if rest == 1:
        return total
    bag = []
    collect(rest, bag)
    bag.sort()
    run_prime = bag[0]
    term = 1
    power = 1
    for p in bag:
        if p == run_prime:
            power *= p
            term += power
        else:
            total *= term
            run_prime = p
            power = p
            term = 1 + p
    return total * term


def solve(data):
    """Map raw input bytes (N then N integers) to answer bytes."""
    numbers = data.split()
    if not numbers:
        return b""
    count = int(numbers[0])
    cache = {}
    lines = []
    for token in numbers[1:1 + count]:
        x = int(token)
        answer = cache.get(x)
        if answer is None:
            answer = sigma(x)
            cache[x] = answer
        lines.append(str(answer))
    return ("\n".join(lines) + "\n").encode()


def main():
    try:
        names = [name for name in os.listdir("/input")
                 if name.endswith(".in")]
    except OSError:
        names = []
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open("/input/" + name, "rb") as handle:
                payload = handle.read()
            with open("/output/" + name[:-3] + ".out", "wb") as handle:
                handle.write(solve(payload))
    else:
        chunks = []
        while True:
            chunk = os.read(0, 1 << 16)
            if not chunk:
                break
            chunks.append(chunk)
        os.write(1, solve(b"".join(chunks)))


if __name__ == "__main__":
    main()
    os._exit(0)
