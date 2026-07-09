#Recursion

def Recurfib(num:int) -> int:
    if num <= 1:
        return num
    else:
        return Recurfib(num-1) + Recurfib(num-2)


#test case
print(Recurfib(7))