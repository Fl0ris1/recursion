n=int(input("Input A Number: "))

def sum_of_digits(n):
    if n==0:
        return 0
    else:
        return (n%10 + sum_of_digits(int(n//10)))
    
print(f"The Sum Of The Digits Is: {sum_of_digits(n)}")