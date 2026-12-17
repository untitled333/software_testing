from typing import Optional

def max(*args: int) -> Optional[int]:
    '''Returns maximum value or None if there are no arguments'''
    if not args:
        return None
    result = args[0]
    for x in args[1:]:
        if x > result:
            result = x
    return result

def min(*args: int) -> Optional[int]:
    '''Returns minimum value or None if there are no arguments'''
    if not args:
        return None
    result = args[0]
    for x in args[1:]:
        if x < result:
            result = x
    return result

def sign(val: int) -> Optional[int]:
    '''Returns -1 if lavue is less then 0, 1 if value is greater than 0, 0 if value is zero'''
    if val > 0:
        return 1
    if val < 0:
        return -1
    return 0

def avg(*args: int) -> Optional[float]:
    '''Returns average value of the list of value'''
    if not args:
        return None
    total = 0
    for x in args:
        total += x
    return total / len(args)

def median(*args: int) -> Optional[float]:
    '''Returns the median of the unsorted list of values'''
    if not args:
        return None
    s = sorted(args)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return s[mid]
    return (s[mid - 1] + s[mid]) / 2