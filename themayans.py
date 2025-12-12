import sys

alfabeto = {"*": 0,
            ".": 1,
            "..": 2, 
            "...": 3, 
            "....": 4, 
            "-":5, 
            "-.": 6, 
            "-..": 7, 
            "-...": 8, 
            "-....": 9, 
            "--": 10, 
            "--.": 11, 
            "--..": 12, 
            "--...": 13, 
            "--....":14, 
            "---": 15, 
            "---.": 16, 
            "---..": 17, 
            "---...": 18, 
            "---....": 19}
elevado = {0 : 1, 1: 20, 2:400, 3:8000, 4: 160000, 5: 3200000, 6: 64000000, 7: 1280000000, 8: 25600000000}

while True:
    a = list(map(str, input().split(" ")))
    a.reverse()
    resultado = 0
    for i in range(len(a)):
        if len(a) == 1 and a[i] == "*":
            print(0)
            sys.exit()
        resultado += alfabeto[a[i]] * elevado[i]
    print(resultado)