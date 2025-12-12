a = int(input())

for i in range(a):
    b = int(input())
    c = int(input())
    if b > c and b + c > 40:
        print("DOROTHY DECIDE E A NONNA VAI")
    elif b < c and b + c > 40:
        print("DAGMAR DECIDE E A NONNA VAI")
    elif b < c and b + c <= 40:
        print("DAGMAR DECIDE")
    else:
        print("DOROTHY DECIDE")
