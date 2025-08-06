def num(a):
 if a==0 or a==1 :
    return 1 
 else :
    return num(a-1)+ num (a-2)
b=int(input("Enter a value to find fabbionai series "))
print(num(b))
