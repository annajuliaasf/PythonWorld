def fatorial(num, show=False):
    fat = 1
    for n in range(num, 0, -1):
        if show == True:
            print(f" {n} x", end=" ")
        else:
            print(fat)
            fat *= n  
            
    return fat


fatorial(5, True)