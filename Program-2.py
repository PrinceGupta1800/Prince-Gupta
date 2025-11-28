def odd_sequence(a):
    return [2*i - 1 for i in range(1, a+1)]

for a in (1,2,3,4):
    print(a, "->", ", ".join(map(str, odd_sequence(a))))
