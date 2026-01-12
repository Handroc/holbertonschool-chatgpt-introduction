#!/usr/bin/python3
import sys

def factorial(n):
    result = 1

    while n > 1:
        result *= n
        n -= 1  # FIX: decrement n to prevent infinite loop

    return result

# FIX: ensure the user provided exactly one argument
if len(sys.argv) != 2:
    print("Usage: ./factorial.py <number>")
    sys.exit(1)

# FIX: convert input safely after argument check
f = factorial(int(sys.argv[1]))
print(f)
