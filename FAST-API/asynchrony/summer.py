def odds(start,stop):
    for odd in range(start,stop+1,2):
        yield odd

g=odds(3,15)  
print(list(g))    

g1=odds(1,17)
for x in g1:
    print(x)


def main():
    odd_values=[odd for odd in odds(3,15)]
    print(odd_values)
    odd2=print(tuple(odds(3,14)))


if __name__=="__main__":
    main()


    