inp=int(input("input a number"))
def reverse(x):
    if x==0:
        return ""
    else:
        return(str(x%10)+str(reverse(x//10)))
    
print(reverse(inp))