import math
while True:
    a, b , c = map(float, input().split())
    if a == 0 and b == 0 and c == 0:
        break
    c = c * (3.14159265358979323846/180)
    calc = (1/2) * a * b * math.sin(c) 
    print(f"{calc:.4f}")

