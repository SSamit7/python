import time 
nst= time.strftime("%H:%M:%S")
print(nst);
nst1= int(time.strftime("%H"))
print(nst1)
if(nst1>=0 and nst1<=12 ) :
    print("Good Mornig sir ")
elif(nst1==12):
    print("Good After noon ")
else :
    print("Good Night sir")
    print("I am happy beacuse my excercise is completed and it is correct too:);")