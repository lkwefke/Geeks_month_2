def is_strong_password (p):
    u = 0
    int1 = 0
    l = 0
    s = 0

    for i in p:
        if i.isdigit():
            int1 += 1
        elif i.islower():
            l += 1
        elif i.isupper():
            u += 1
        else:
            s += 1

    return len(p) >= 6 and u >= 1 and l >= 1 and int1 >= 1 and s >= 2


print(is_strong_password('$PassW/12'))
print(is_strong_password('3gT*5?O'))
print(is_strong_password('k2-iR!49;'))

print(is_strong_password('12345'))
print(is_strong_password('password'))
print(is_strong_password('???!!!'))




