a = int(input())
b = int(input())
c = int(input())
d = int(input())

if c >= b and c >= d: 
    b = b * a
    d = d * a
    resultado = (b + d) * 2
    print(resultado)
elif b >= c and b >= d: 
    c = c * a
    d = d * (a * 2)
    resultado = (c + d) * 2
    print(resultado)
else: 
    b = b * (a * 2)
    c = c * a
    resultado = (b + c) * 2
    print(resultado)