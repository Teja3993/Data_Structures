def division_hash(key,m):
    return key%m


import math
def multiply_hash(key,m,A):
    return math.floor(m*((key*A)%1))
# A=0.6


def mid_sqr_hash(key,m):
    sqr_of_key = key*key
    s= str(sqr_of_key)
    n = len(s)
    mid = n//2
    m_t_d = s[mid-1:mid+1]
    middle_twodigit_term = int(m_t_d)
    return middle_twodigit_term%m



