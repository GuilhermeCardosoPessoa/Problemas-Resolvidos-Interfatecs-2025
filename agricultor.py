n = int(input())
for i in range(n):
    a, b, c = input().split()
    a = float(a)
    b = float(b)
    c = int(c)
    if a > 30.0 and b < 50.0 and c == 0:
        print("REGAR")
    else: print("NAO REGAR")