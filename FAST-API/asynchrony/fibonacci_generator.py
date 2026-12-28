# """Yield the first n Fibonacci numbers."""
def fibonacci(n):

    if n==0:
        return
    
    fib=[]

    for i in range(n):
        if i==0 or i==1:
            fib.append(1)
        else:
            fib.append(fib[i-1]+fib[i-2])
        yield fib[i]        




# Better implementation (without using a list)
def fibonacci2(n):
    a,b=1,1

    for i in range(n):
        yield a
        a,b=b,a+b      


print(list(fibonacci2(6)))
# [1, 1, 2, 3, 5, 8]        

print(list(fibonacci2(1)))
# [1]  

print(list(fibonacci2(0)))
# []

fib = fibonacci(6)
print(next(fib))  # 1
print(next(fib))  # 1
print(list(fib))  # [2, 3, 5, 8]