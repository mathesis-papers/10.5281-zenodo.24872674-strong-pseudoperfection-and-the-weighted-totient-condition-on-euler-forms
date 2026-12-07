from itertools import combinations
from math import isqrt


LIMIT = 20_000


def divisors(number):
    return sorted({factor for low in range(1, isqrt(number) + 1)
                   if number % low == 0 for factor in (low, number // low)})


def factorization(number, primes):
    powers = {}
    for prime in primes:
        if prime * prime > number:
            break
        while number % prime == 0:
            powers[prime] = 1 + powers.get(prime, 0)
            number //= prime
    if number > 1:
        powers[number] = 1
    return powers


def orbit_subset(number, parts):
    weights = [divisor + number // divisor if divisor * divisor < number else divisor
               for divisor in parts if divisor * divisor <= number]
    reachable = 1
    mask = (1 << (2 * number + 1)) - 1
    for weight in weights:
        reachable = (reachable | (reachable << weight)) & mask
    return bool(reachable >> (2 * number))


def direct_subset(number, parts):
    for length in range(1, len(parts) + 1):
        for subset in combinations(parts, length):
            if sum(subset) == 2 * number and all(number // term in subset for term in subset):
                return True
    return False


def main():
    primes = [value for value in range(2, LIMIT + 1) if len(divisors(value)) == 2]
    euler = {}
    for prime in primes:
        if prime % 4 != 1:
            continue
        power, exponent = prime, 1
        while power <= LIMIT:
            for root in range(1, isqrt(LIMIT // power) + 1):
                if root % prime:
                    number = power * root * root
                    assert number not in euler
                    euler[number] = prime, exponent, root
            power *= prime**4
            exponent += 4

    for number in range(1, LIMIT + 1):
        odd_powers = [(prime, exponent) for prime, exponent in
                      factorization(number, primes).items() if exponent % 2]
        by_factorization = (len(odd_powers) == 1 and odd_powers[0][0] % 4 == 1
                            and odd_powers[0][1] % 4 == 1)
        assert by_factorization == (number in euler)

    for number in range(1, 401):
        parts = divisors(number)
        assert orbit_subset(number, parts) == direct_subset(number, parts)

    square_sums = {root: sum(divisors(root**2)) for root in range(1, isqrt(LIMIT) + 1)}
    compatible = 0
    witnesses = []
    higher = 0
    for number in range(1, LIMIT + 1):
        if number in euler:
            prime, exponent, root = euler[number]
            allowed = prime <= square_sums[root]
            higher += exponent > 1
            compatible += allowed
            if orbit_subset(number, divisors(number)):
                assert allowed
                witnesses.append(number)
        assert compatible**4 <= 5**4 * number**3

    print(f"Positive integers through {LIMIT}: independent Euler-form classifications agree.")
    print("Positive integers through 400: complementary orbit sums agree with direct subset enumeration.")
    print(f"Euler forms: {len(euler)} ({higher} with prime exponent at least five).")
    print(f"Euler forms in the complementary-divisor set: {len(witnesses)}.")
    print("Witnessed integers:", ", ".join(map(str, witnesses)) or "none")
    print(f"Euler forms allowed by the prime-power obstruction: {compatible}.")
    print(f"The allowed count is at most 5 X^(3/4) for every integer 1 <= X <= {LIMIT}.")
    print("The weighted inequality is not tested by these finite counts.")


if __name__ == "__main__":
    main()
