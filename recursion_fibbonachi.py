def fibbonachi(c):
    if c<=1:
        return c
    else: 
        return fibbonachi(c-1) + fibbonachi(c-2)    
    
for i in range(0,10):
    print(fibbonachi(i),end=" ")