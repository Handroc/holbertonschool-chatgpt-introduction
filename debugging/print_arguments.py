#!/usr/bin/python3
import sys

# FIX: iterate directly over arguments instead of using indexes
for arg in sys.argv[1:]:
    print(arg)
