
def fibonnaci(n):
    """
    Calculate the nth element of the Fibonacci sequence recursively.
    Base cases: F(0) = 0, F(1) = 1.
    Recursive step: F(n) = F(n - 1) + F(n - 2).
    """
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonnaci(n - 1) + fibonnaci(n - 2)


def gcd(a, b):
    """
    Find the greatest common divisor (GCD) of two integers using Euclid's algorithm.
    Base case: When b is 0, the GCD is a.
    Recursive step: gcd(a, b) = gcd(b, a % b).
    """
    if b == 0:
        return abs(a)
    return gcd(b, a % b)


def compareTo(s1, s2):
    """
    Recursively compare two strings lexicographically.
    Returns a negative number if s1 < s2, 0 if s1 == s2, and a positive number if s1 > s2.
    """
    # Base case 1: Both strings are empty, meaning they are equal
    if len(s1) == 0 and len(s2) == 0:
        return 0

    # Base case 2: One string runs out of characters before the other
    if len(s1) == 0:
        return -1
    if len(s2) == 0:
        return 1

    # Base case 3: The current first characters differ; compare their Unicode values
    if s1[0] != s2[0]:
        return ord(s1[0]) - ord(s2[0])

    # Recursive step: First characters match, so slice them off and compare the rest
    return compareTo(s1[1:], s2[1:])


if __name__ == "__main__":
    # Quick verification tests
    print("Fibonacci(6):", fibonnaci(6))          # Expected: 8
    print("GCD(48, 18):", gcd(48, 18))            # Expected: 6
    print("compareTo('apple', 'banana'):", compareTo("apple", "banana"))  # Expected: < 0
    print("compareTo('test', 'test'):", compareTo("test", "test"))        # Expected: 0
    print("compareTo('zebra', 'ant'):", compareTo("zebra", "ant"))        # Expected: > 0
