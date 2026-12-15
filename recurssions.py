def fibonnaci(n):
    
    ## calculates the nth element of the fibonacci sequence recursive
    ## base cases: F(0) = 0, F(1) = 1.
    ## recursive step: F(n) = F(n - 1) + F(n - 2).

    if n < 0:
        raise ValueError("Input must be a non negative integer.")
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fibonnaci(n - 1) + fibonnaci(n - 2)


def gcd(a, b):
    
    ## finds the greatest common divisor of two integers using euclid's algorithm
    ## base case: when b is 0, the GCD is a.
    ## recursive step: gcd(a, b) = gcd(b, a % b).

    if b == 0:
        return abs(a)
    return gcd(b, a % b)


def compareTo(s1, s2):
    
    ## recursively compares the two strings lexicographically.
    ## returns a negative number if s1 < s2, 0 if s1 == s2, and a positive number if s1 > s2.

    # case 1: both strings are empty, meaning they are equal
    if len(s1) == 0 and len(s2) == 0:
        return 0

    # case 2: one string runs out of characters before the other
    if len(s1) == 0:
        return -1
    if len(s2) == 0:
        return 1

    # case 3: the current first characters differ and compare their unicode values
    if s1[0] != s2[0]:
        return ord(s1[0]) - ord(s2[0])

    # recursive step: first characters match, so slice them off and compare the rest
    return compareTo(s1[1:], s2[1:])


if __name__ == "__main__":
    # quick verification tests
    print("Fibonacci(6):", fibonnaci(6))          
    print("GCD(48, 18):", gcd(48, 18))            
    print("compareTo('apple', 'banana'):", compareTo("apple", "banana"))  
    print("compareTo('test', 'test'):", compareTo("test", "test"))         
    print("compareTo('zebra', 'ant'):", compareTo("zebra", "ant"))      
